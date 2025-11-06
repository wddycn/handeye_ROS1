#!/usr/bin/env python3

import rospy
from DrRobotController_six_axes_can.msg import free
# import DrRobotController_six_axes as dr

def callback(data):
    import DrRobotController_six_axes as dr
    dr.free(id_num=data.id_num)
    rospy.loginfo("free_node")


def listener():
    rospy.init_node("free", anonymous=True)
    rospy.Subscriber("free", free, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()

