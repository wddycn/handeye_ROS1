#!/usr/bin/env python3

import rospy
from DrRobotController_six_axes_can.msg import motor_control_step_angle
# import DrRobotController_six_axes as dr

def callback(data):
    import DrRobotController_six_axes as dr
    dr.motor_control_step_angle(id_num=data.id_num, joint_num=data.joint_num, angle=data.angle, speed=data.speed, param=data.param, mode=data.mode)
    rospy.loginfo("motor_control_step_angle_node")


def listener():
    rospy.init_node("motor_control_step_angle", anonymous=True)
    rospy.Subscriber("motor_control_step_angle", motor_control_step_angle, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()

