#!/usr/bin/env python3

import rospy
from DrEmpower_can.msg import step_angle
# import DrEmpower as dr

def callback(data):
    import DrEmpower as dr
    dr.step_angle(id_num=data.id_num, angle=data.angle, speed=data.speed, param=data.param, mode=data.mode)
    rospy.loginfo("step_angle_node")


def listener():
    rospy.init_node("step_angle", anonymous=True)
    rospy.Subscriber("step_angle", step_angle, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()

