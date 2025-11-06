#!/usr/bin/env python3

import rospy
from DrRobotController_six_axes_can.msg import motor_control_impedance_control
# import DrRobotController_six_axes as dr

def callback(data):
    import DrRobotController_six_axes as dr
    dr.motor_control_impedance_control(id_num=data.id_num, joint_num=data.joint_num, angle=data.angle, speed=data.speed, tff=data.tff, kp=data.kp, kd=data.kd)
    rospy.loginfo("motor_control_impedance_control_node")


def listener():
    rospy.init_node("motor_control_impedance_control", anonymous=True)
    rospy.Subscriber("motor_control_impedance_control", motor_control_impedance_control, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()

