#!/usr/bin/env python3

import rospy
from DrRobotController_six_axes_can.msg import write_joint_motor_property
# import DrRobotController_six_axes as dr

def callback(data):
    import DrRobotController_six_axes as dr
    dr.write_joint_motor_property(id_num=data.id_num, joint_num=data.joint_num, property=data.property, value=data.value)
    rospy.loginfo("write_joint_motor_property_node")


def listener():
    rospy.init_node("write_joint_motor_property", anonymous=True)
    rospy.Subscriber("write_joint_motor_property", write_joint_motor_property, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()

