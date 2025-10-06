from API.rc_api import RobotApi


def to_meters(p):
    return tuple(x * 0.001 for x in p)


if __name__ == '__main__':
    robot = RobotApi("10.10.10.10")

    # get joint positions
    # res = robot.motion.joint.get_actual_position()
    # print(res)

    p1 = (-374, 485, 68)
    p2 = (-46, 565, 68)
    p_home = (122., 316., 385.)
    rot = (-180., 0., -45.)

    p1 = to_meters(p1)
    p2 = to_meters(p2)
    p_home = to_meters(p_home)

    robot.controller_state.set('run', await_sec=120)

    while True:
        robot.motion.linear.add_new_waypoint(p_home + rot)
        robot.motion.linear.add_new_waypoint(p1 + rot)
        robot.motion.linear.add_new_waypoint(p2 + rot)

        robot.motion.mode.set('move')
        robot.motion.wait_waypoint_completion(0)
