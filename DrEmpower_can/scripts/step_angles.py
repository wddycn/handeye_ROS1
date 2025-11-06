#!/usr/bin/env python3

import rospy
from DrEmpower_can.msg import step_angles
# import DrEmpower as dr

def callback(data):
    import DrEmpower as dr
    dr.step_angles(id_list=data.id_list, angle_list=data.angle_list, speed=data.speed, param=data.param, mode=data.mode)
    rospy.loginfo("step_angles_node")


def listener():
    rospy.init_node("step_angles", anonymous=True)
    rospy.Subscriber("step_angles", step_angles, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()

