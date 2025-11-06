#!/usr/bin/env python3

import rospy
from DrEmpower_can.msg import set_speed_adaptive
# import DrEmpower as dr

def callback(data):
    import DrEmpower as dr
    dr.set_speed_adaptive(id_num=data.id_num, speed_adaptive=data.speed_adaptive)
    rospy.loginfo("set_speed_adaptive_node")


def listener():
    rospy.init_node("set_speed_adaptive", anonymous=True)
    rospy.Subscriber("set_speed_adaptive", set_speed_adaptive, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()

