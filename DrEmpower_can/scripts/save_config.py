#!/usr/bin/env python3

import rospy
from DrEmpower_can.msg import save_config
# import DrEmpower as dr

def callback(data):
    import DrEmpower as dr
    dr.save_config(id_num=data.id_num)
    rospy.loginfo("save_config_node")


def listener():
    rospy.init_node("save_config", anonymous=True)
    rospy.Subscriber("save_config", save_config, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()

