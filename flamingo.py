# ---------------------------------------------------------------- flamingo
_FL = np.array([-0.19988, 0.13868, 0.52176, 0.23624, -1.02133, -0.22471, 0.77473, -0.63599, 0.26366, 0.61083, 0.14843, -0.50425, 0.36708, 1.50795, -0.68195, -0.78822])
_FL_Q = _FL[2:]
_FL_G = None
_FL_GRACE = 2.5     # 발을 들 때까지 주는 시간(초)


def _fl_quat():
    r, p = _FL[0], _FL[1]
    cr, sr, cp, sp = np.cos(r / 2), np.sin(r / 2), np.cos(p / 2), np.sin(p / 2)
    return np.array([cp * cr, cp * sr, sp * cr, -sp * sr])


def _fl_grav():
    global _FL_G
    if _FL_G is None:
        R = np.zeros(9)
        mujoco.mju_quat2Mat(R, _fl_quat())
        _FL_G = R.reshape(3, 3).T @ np.array([0.0, 0.0, -1.0])
    return _FL_G


def _fl_alone(env):
    c = env.foot_contact_state
    return c["left"] and not c["right"]


def _fl_tilt(env):
    d = env._projected_gravity() - _fl_grav()
    s = float(d @ d)
    return 0.5 * float(np.exp(-s / 0.3)) + 0.5 * float(np.exp(-s / 0.03))


_FL_V3 = os.environ.get("FLAMINGO_V3", "1") == "1"   # 중심을 먼저 옮긴 뒤 드는 것만 점수로 쳐 준다


def _fl_gate(env):
    if not _FL_V3:
        return 1.0
    d, m = env.data, env.model
    com, f = d.subtree_com[env.trunk_body_id], d.geom_xpos[env.foot_geoms["left"]]
    return float(np.exp(-((com[0] - f[0]) ** 2 + (com[1] - f[1]) ** 2) / 0.03 ** 2))


def _fl_fall(env):
    g = env._projected_gravity()
    return -1.0 if g[2] > -0.6 else 0.0


def _fl_hold(env):
    return (0.4 + 0.6 * _fl_tilt(env)) * _fl_gate(env) if _fl_alone(env) else 0.0


def _fl_high(env):
    if not _fl_alone(env):
        return 0.0
    return float(np.clip((_foot_z(env, "right") - _foot_z(env, "left")) / 0.06, 0.0, 1.0)) * _fl_gate(env)


def _fl_pose(env):
    e = env._joint_qpos() - _FL_Q
    w = np.array([1, 1, 1, 1, 1, .3, .3, .3, .3, 1, 1, 1, 1, .5])
    s = float((w * e * e).sum())
    return 0.5 * float(np.exp(-s / 3.0)) + 0.5 * float(np.exp(-s / 0.5))


def _fl_com(env):
    d, m = env.data, env.model
    com = d.subtree_com[env.trunk_body_id]
    f = d.geom_xpos[env.foot_geoms["left"]]
    s = float((com[0] - f[0]) ** 2 + (com[1] - f[1]) ** 2)
    return 0.5 * float(np.exp(-s / 0.05 ** 2)) + 0.5 * float(np.exp(-s / 0.02 ** 2))


def _fl_time(env):
    return float(env.data.time) - getattr(env, "_fl_t0", 0.0)


def _fl_reset(env):
    env._fl_t0 = float(env.data.time)
    if env.last_spawn != "standing":
        env._fl_t0 -= _FL_GRACE - 0.3
    env._fl_down = 0


def _fl_fail(env):
    env._fl_down = env._fl_down + 1 if env.foot_contact_state["right"] else 0
    return _fl_time(env) > _FL_GRACE and env._fl_down >= 3


def _stand_spawn_flamingo(env):
    r, d, m = env._rng, env.data, env.model
    d.qpos[:] = 0.0
    d.qpos[3:7] = _fl_quat()
    q = _FL_Q + r.uniform(-0.06, 0.06, 14)
    if r.uniform() < 0.4:      # 두 발로 선 자세와 목표 자세 사이의 중간에서도 출발
        a = r.uniform(0.3, 1.0)
        q = a * q + (1 - a) * C.DEFAULT_POSE
        quat = d.qpos[3:7] * a
        quat[0] += 1 - a
        d.qpos[3:7] = quat / np.linalg.norm(quat)
    d.qpos[env.joint_qpos_adr] = q
    d.qpos[2] = 0.3
    d.qvel[:] = 0.0
    d.qvel[3:5] = r.uniform(-0.2, 0.2, 2)
    mujoco.mj_forward(m, d)
    lo = 1e9
    for g in env.foot_geoms.values():
        k = m.geom_dataid[g]
        v = m.mesh_vert[m.mesh_vertadr[k]:m.mesh_vertadr[k] + m.mesh_vertnum[k]]
        lo = min(lo, float((v @ d.geom_xmat[g].reshape(3, 3).T)[:, 2].min() + d.geom_xpos[g][2]))
    d.qpos[2] -= lo - 0.001
    d.ctrl[:14] = q[:14] if m.nu == 14 else d.ctrl[:14]
    mujoco.mj_forward(m, d)
    env.prev_joint_vel = env._joint_vel().copy()
    return env._get_obs()


_register(Behavior(
    id="flamingo", emoji="🦩", title="Stand like a flamingo",
    description="Hold a real one-leg flamingo stand: right foot up, never touching down again.",
    how_it_learns="Rehearses from the finished pose and from standing; touching down ends the try.",
    keywords=("real flamingo", "flamingo"), suggest="stand like a flamingo",
    terms=(
        RewardTerm("one_foot", "Big points for standing on the left foot only", 4.0, _fl_hold),
        RewardTerm("foot_high", "Points for lifting the right foot about 6 cm", 2.0, _fl_high),
        RewardTerm("flamingo_pose", "Points for matching the flamingo pose", 2.0, _fl_pose),
        RewardTerm("over_foot", "Points for keeping the weight over the standing foot", 1.5, _fl_com),
        RewardTerm("flat_stance_foot", "Points for keeping the left foot flat", 1.0, _stance_flat("left")),
        RewardTerm("stay_home", "Penalty for wandering", 1.0, _stay_home_pen, is_penalty=True),
        RewardTerm("face_home", "Penalty for twisting", 0.5, _face_home_pen, is_penalty=True),
        RewardTerm("calm_body", "Penalty for wobbling", 1.0, _still_body_pen, is_penalty=True),
        RewardTerm("smooth_moves", "Penalty for jerky movements", 1.5, _action_rate_pen, is_penalty=True),
        RewardTerm("gentle_joints", "Penalty for flailing", 1.5, _joint_vel_pen, is_penalty=True),
        RewardTerm("save_energy", "Penalty for straining the motors", 0.5, _torque_pen, is_penalty=True),
    ) + ((RewardTerm("no_fall", "Penalty for tipping over", 15.0, _fl_fall, is_penalty=True), RewardTerm("head_up_pull", "Points for a raised head", 0.6, _head_up_pull)) if _FL_V3 else ()),
    default_steps=8_000_000, success_metric="seconds on one foot without touching down",
    episode_s=12.0, symmetric=False,
    spawn_families=((float(os.environ.get("FLAMINGO_MIX", "0.15")), _stand_spawn_flamingo),),
    reset_fn=_fl_reset, terminate_fn=_fl_fail,
))
