#!/usr/bin/env python3

import rospy
from DrRobotController_six_axes_can.msg import set_arm_poses_curve_pre
# import DrRobotController_six_axes as dr

def callback(data):
    import DrRobotController_six_axes as dr
    dr.set_arm_poses_curve_pre(id_num=data.id_num, pls_temp=data.pls_temp, theta_P_Y_Rs_temp=data.theta_P_Y_Rs_temp)
    rospy.loginfo("set_arm_poses_curve_pre_node")


def listener():
    rospy.init_node("set_arm_poses_curve_pre", anonymous=True)
    rospy.Subscriber("set_arm_poses_curve_pre", set_arm_poses_curve_pre, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()

