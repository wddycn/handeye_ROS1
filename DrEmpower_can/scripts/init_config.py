#!/usr/bin/env python3

import rospy
from DrEmpower_can.msg import init_config
# import DrEmpower as dr

def callback(data):
    import DrEmpower as dr
    dr.init_config(id_num=data.id_num)
    rospy.loginfo("init_config_node")


def listener():
    rospy.init_node("init_config", anonymous=True)
    rospy.Subscriber("init_config", init_config, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()

