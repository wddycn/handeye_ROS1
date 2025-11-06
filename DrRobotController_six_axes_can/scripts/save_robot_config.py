#!/usr/bin/env python3

import rospy
from DrRobotController_six_axes_can.msg import save_robot_config
# import DrRobotController_six_axes as dr

def callback(data):
    import DrRobotController_six_axes as dr
    dr.save_robot_config(id_num=data.id_num)
    rospy.loginfo("save_robot_config_node")


def listener():
    rospy.init_node("save_robot_config", anonymous=True)
    rospy.Subscriber("save_robot_config", save_robot_config, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()

