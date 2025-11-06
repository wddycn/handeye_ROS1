#!/usr/bin/env python3

import rospy
from DrRobotController_six_axes_can.msg import read_param_pose_done
# import DrRobotController_six_axes as dr

def callback(data):
    import DrRobotController_six_axes as dr
    value = dr.read_param_pose_done(id_num=data.id_num, property=data.property)
    rospy.loginfo("read_param_pose_done_node: %f" , value)


def listener():
    rospy.init_node("read_param_pose_done", anonymous=True)
    rospy.Subscriber("read_param_pose_done", read_param_pose_done, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()

