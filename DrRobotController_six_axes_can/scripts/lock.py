#!/usr/bin/env python3

import rospy
from DrRobotController_six_axes_can.msg import lock
# import DrRobotController_six_axes as dr

def callback(data):
    import DrRobotController_six_axes as dr
    dr.lock(id_num=data.id_num)
    rospy.loginfo("lock_node")


def listener():
    rospy.init_node("lock", anonymous=True)
    rospy.Subscriber("lock", lock, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()

