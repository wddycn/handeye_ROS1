#!/usr/bin/env python3

import rospy
from DrRobotController_six_axes_can.msg import show_pose_x_y_z
# import DrRobotController_six_axes as dr

def callback(data):
    import DrRobotController_six_axes as dr
    print(dr.show_pose_x_y_z(id_num=data.id_num))
    rospy.loginfo("show_pose_x_y_z_node")


def listener():
    rospy.init_node("show_pose_x_y_z", anonymous=True)
    rospy.Subscriber("show_pose_x_y_z", show_pose_x_y_z, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()