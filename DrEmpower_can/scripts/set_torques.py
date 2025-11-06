#!/usr/bin/env python3

import rospy
from DrEmpower_can.msg import set_torques
# import DrEmpower as dr

def callback(data):
    import DrEmpower as dr
    dr.set_torques(id_list=data.id_list, torque_list=data.torque_list, param=data.param, mode=data.mode)
    rospy.loginfo("set_torques_node")


def listener():
    rospy.init_node("set_torques", anonymous=True)
    rospy.Subscriber("set_torques", set_torques, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()

