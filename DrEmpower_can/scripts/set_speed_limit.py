#!/usr/bin/env python3

import rospy
from DrEmpower_can.msg import set_speed_limit
# import DrEmpower as dr

def callback(data):
    import DrEmpower as dr
    dr.set_speed_limit(id_num=data.id_num,speed_limit=data.speed_limit)
    rospy.loginfo("set_speed_limit_node")


def listener():
    rospy.init_node("set_speed_limit", anonymous=True)
    rospy.Subscriber("set_speed_limit", set_speed_limit, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()

