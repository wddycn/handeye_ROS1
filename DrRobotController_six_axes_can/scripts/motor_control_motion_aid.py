#!/usr/bin/env python3

import rospy
from DrRobotController_six_axes_can.msg import motor_control_motion_aid
# import DrRobotController_six_axes as dr

def callback(data):
    import DrRobotController_six_axes as dr
    dr.motor_control_motion_aid(id_num=data.id_num, joint_num=data.joint_num, angle=data.angle, speed=data.speed, angle_err=data.angle_err, 
                  speed_err=data.speed_err, torque=data.torque)
    rospy.loginfo("motor_control_motion_aid_node")


def listener():
    rospy.init_node("motor_control_motion_aid", anonymous=True)
    rospy.Subscriber("motor_control_motion_aid", motor_control_motion_aid, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()

