#!/usr/bin/env python3

import rospy
from DrRobotController_six_axes_can.msg import detect_joints
# import DrRobotController_six_axes as dr

def callback(data):
    import DrRobotController_six_axes as dr
    print(dr.detect_joints(id_num=data.id_num, n=data.n))
    rospy.loginfo("detect_joints_node")


def listener():
    rospy.init_node("detect_joints", anonymous=True)
    rospy.Subscriber("detect_joints", detect_joints, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()

