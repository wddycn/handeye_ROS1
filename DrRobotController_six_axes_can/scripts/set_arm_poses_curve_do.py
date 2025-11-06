#!/usr/bin/env python3

import rospy
from DrRobotController_six_axes_can.msg import set_arm_poses_curve_do
# import DrRobotController_six_axes as dr

def callback(data):
    import DrRobotController_six_axes as dr
    dr.set_arm_poses_curve_do(id_num=data.id_num, t=data.t)
    rospy.loginfo("set_arm_poses_curve_do_node")


def listener():
    rospy.init_node("set_arm_poses_curve_do", anonymous=True)
    rospy.Subscriber("set_arm_poses_curve_do", set_arm_poses_curve_do, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()

