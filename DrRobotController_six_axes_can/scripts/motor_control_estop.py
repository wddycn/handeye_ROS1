#!/usr/bin/env python3

import rospy
from DrRobotController_six_axes_can.msg import motor_control_estop
# import DrRobotController_six_axes as dr

def callback(data):
    import DrRobotController_six_axes as dr
    dr.motor_control_estop(id_num=data.id_num, joint_num=data.joint_num)
    rospy.loginfo("motor_control_estop_node")


def listener():
    rospy.init_node("motor_control_estop", anonymous=True)
    rospy.Subscriber("motor_control_estop", motor_control_estop, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()

