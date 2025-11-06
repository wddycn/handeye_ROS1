#!/usr/bin/env python3

import rospy
from DrRobotController_six_axes_can.msg import robot_estop
# import DrRobotController_six_axes as dr

def callback(data):
    import DrRobotController_six_axes as dr
    dr.robot_estop(id_num=data.id_num)
    rospy.loginfo("robot_estop_node")


def listener():
    rospy.init_node("robot_estop", anonymous=True)
    rospy.Subscriber("robot_estop", robot_estop, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()

