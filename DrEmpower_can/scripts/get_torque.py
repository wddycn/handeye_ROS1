#!/usr/bin/env python3

import rospy
from DrEmpower_can.msg import get_torque
# import DrEmpower as dr

def callback(data):
    import DrEmpower as dr
    torque = dr.get_torque(id_num=data.id_num)
    rospy.loginfo("get_torque_node: %f" , torque)


def listener():
    rospy.init_node("get_torque", anonymous=True)
    rospy.Subscriber("get_torque", get_torque, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()

