#!/usr/bin/env python3

import rospy
from DrRobotController_six_axes_can.msg import tutorial_do
# import DrRobotController_six_axes as dr

def callback(data):
    import DrRobotController_six_axes as dr
    dr.tutorial_do(id_num=data.id_num, t=data.t)
    rospy.loginfo("tutorial_do_node")


def listener():
    rospy.init_node("tutorial_do", anonymous=True)
    rospy.Subscriber("tutorial_do", tutorial_do, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()

