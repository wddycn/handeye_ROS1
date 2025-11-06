#!/usr/bin/env python3

import rospy
from DrRobotController_six_axes_can.msg import motor_control_save_config
# import DrRobotController_six_axes as dr

def callback(data):
    import DrRobotController_six_axes as dr
    dr.motor_control_save_config(id_num=data.id_num, joint_num=data.joint_num)
    rospy.loginfo("motor_control_save_config_node")


def listener():
    rospy.init_node("motor_control_save_config", anonymous=True)
    rospy.Subscriber("motor_control_save_config", motor_control_save_config, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()

