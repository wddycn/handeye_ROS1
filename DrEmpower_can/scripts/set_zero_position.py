#!/usr/bin/env python3

import rospy
from DrEmpower_can.msg import set_zero_position
# import DrEmpower as dr

def callback(data):
    import DrEmpower as dr
    dr.set_zero_position(id_num=data.id_num)
    rospy.loginfo("set_zero_position_node")


def listener():
    rospy.init_node("set_zero_position", anonymous=True)
    rospy.Subscriber("set_zero_position", set_zero_position, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()