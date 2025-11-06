#!/usr/bin/env python3

import rospy
from DrRobotController_six_axes_can.msg import out_of_gravity_compensation
# import DrRobotController_six_axes as dr

def callback(data):
    import DrRobotController_six_axes as dr
    dr.out_of_gravity_compensation(id_num=data.id_num)
    rospy.loginfo("out_of_gravity_compensation_node")


def listener():
    rospy.init_node("out_of_gravity_compensation", anonymous=True)
    rospy.Subscriber("out_of_gravity_compensation", out_of_gravity_compensation, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()

