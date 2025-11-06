#!/usr/bin/env python3

import rospy
from DrRobotController_six_axes_can.msg import detect_pose_x_y_z
# import DrRobotController_six_axes as dr

def callback(data):
    import DrRobotController_six_axes as dr
    print(dr.detect_pose_x_y_z(id_num=data.id_num))
    rospy.loginfo("detect_pose_x_y_z_node")


def listener():
    rospy.init_node("detect_pose_x_y_z", anonymous=True)
    rospy.Subscriber("detect_pose_x_y_z", detect_pose_x_y_z, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()