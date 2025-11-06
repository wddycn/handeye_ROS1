#!/usr/bin/env python3

import rospy
from DrRobotController_six_axes_can.msg import motor_control_set_speed_adaptive
# import DrRobotController_six_axes as dr

def callback(data):
    import DrRobotController_six_axes as dr
    dr.motor_control_set_speed_adaptive(id_num=data.id_num, joint_num=data.joint_num, speed_adaptive=data.speed_adaptive)
    rospy.loginfo("motor_control_set_speed_adaptive_node")


def listener():
    rospy.init_node("motor_control_set_speed_adaptive", anonymous=True)
    rospy.Subscriber("motor_control_set_speed_adaptive", motor_control_set_speed_adaptive, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()

