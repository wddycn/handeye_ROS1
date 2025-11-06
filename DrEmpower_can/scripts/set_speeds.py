#!/usr/bin/env python3

import rospy
from DrEmpower_can.msg import set_speeds
# import DrEmpower as dr

def callback(data):
    import DrEmpower as dr
    dr.set_speeds(id_list=data.id_list, speed_list=data.speed_list, param=data.param, mode=data.mode)
    rospy.loginfo("set_speeds_node")


def listener():
    rospy.init_node("set_speeds", anonymous=True)
    rospy.Subscriber("set_speeds", set_speeds, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()

