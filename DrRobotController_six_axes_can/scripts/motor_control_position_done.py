#!/usr/bin/env python3

import rospy
from DrRobotController_six_axes_can.msg import motor_control_position_done
# import DrRobotController_six_axes as dr

def callback(data):
    import DrRobotController_six_axes as dr
    dr.motor_control_position_done(id_num=data.id_num, joint_num=data.joint_num)
    rospy.loginfo("motor_control_position_done_node")


def listener():
    rospy.init_node("motor_control_position_done", anonymous=True)
    rospy.Subscriber("motor_control_position_done", motor_control_position_done, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()

