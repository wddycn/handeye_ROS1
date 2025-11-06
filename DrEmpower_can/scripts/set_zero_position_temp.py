#!/usr/bin/env python3

import rospy
from DrEmpower_can.msg import set_zero_position_temp
# import DrEmpower as dr

def callback(data):
    import DrEmpower as dr
    dr.set_zero_position_temp(id_num=data.id_num)
    rospy.loginfo("set_zero_position_temp_node")


def listener():
    rospy.init_node("set_zero_position_temp", anonymous=True)
    rospy.Subscriber("set_zero_position_temp", set_zero_position_temp, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()