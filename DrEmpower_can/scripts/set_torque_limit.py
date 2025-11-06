#!/usr/bin/env python3

import rospy
from DrEmpower_can.msg import set_torque_limit
# import DrEmpower as dr

def callback(data):
    import DrEmpower as dr
    dr.set_torque_limit(id_num=data.id_num,torque_limit=data.torque_limit)
    rospy.loginfo("set_torque_limit_node")


def listener():
    rospy.init_node("set_torque_limit", anonymous=True)
    rospy.Subscriber("set_torque_limit", set_torque_limit, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()

