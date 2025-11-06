#!/usr/bin/env python3

import rospy
from DrRobotController_six_axes_can.msg import pose_done
# import DrRobotController_six_axes as dr

def callback(data):
    import DrRobotController_six_axes as dr
    dr.pose_done(id_num=data.id_num)
    rospy.loginfo("pose_done_node")


def listener():
    rospy.init_node("pose_done", anonymous=True)
    rospy.Subscriber("pose_done", pose_done, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()

