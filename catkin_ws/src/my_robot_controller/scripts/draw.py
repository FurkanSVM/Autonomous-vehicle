#!/usr/bin/env python3
import rospy
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose

posex = 0
posey = 0
theta = 0
i = 0


def pose_callback(msg):
    global posex, posey, theta
    posex = msg.x
    posey = msg.y
    theta = msg.theta


if __name__ == "__main__":
    rospy.init_node("drawcircle")
    rospy.loginfo("Drawing a circle")

    pub = rospy.Publisher("/turtle1/cmd_vel", Twist, queue_size=10)
    rospy.Subscriber("/turtle1/pose", Pose, pose_callback)

    rate = rospy.Rate(2)
    initial_theta = theta
    msg = Twist()
    msg.linear.x = 2.0
    msg.angular.z = 1.0
    pub.publish(msg)
    rate.sleep()
    while theta < 1:
        rospy.Subscriber("/turtle1/pose", Pose, pose_callback)
        pub.publish(msg)
        rospy.loginfo("Current theta: {}".format(theta))
        rate.sleep()
        if rospy.is_shutdown():
            break

    while abs(theta) >= 0.5:
        rospy.Subscriber("/turtle1/pose", Pose, pose_callback)
        pub.publish(msg)
        rospy.loginfo("Current theta: {}".format(theta))
        rate.sleep()

        if rospy.is_shutdown():
            break

    while not rospy.is_shutdown():
        msg.linear.x = 2.0
        msg.angular.z = -1.0
        pub.publish(msg)
        rospy.loginfo("Current theta: {}".format(theta))
        rate.sleep()
