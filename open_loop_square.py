import rospy
from geometry_msgs.msg import Twist

def move_square():
    rospy.init_node('open_loop_square', anonymous=True)
    pub = rospy.Publisher('/turtle1/cmd_vel', Twist, queue_size=10)
    rate = rospy.Rate(10) 
    
    rospy.sleep(1.0)     # 等待订阅者连接

    twist = Twist()

    for i in range(4):
        rospy.loginfo(f"第 {i+1} 条边：直行")          # 直行：线速度 2.0 m/s，持续 1 秒
        twist.linear.x = 2.0
        twist.angular.z = 0.0
        for _ in range(10):  # 10Hz * 1s = 10次
            pub.publish(twist)
            rate.sleep()

        rospy.loginfo(f"第 {i+1} 次转弯")        # 转弯：角速度 1.57 rad/s，持续 1 秒 (约90度)
        twist.linear.x = 0.0
        twist.angular.z = 1.57
        for _ in range(10):
            pub.publish(twist)
            rate.sleep()

    # 停止
    twist.linear.x = 0.0
    twist.angular.z = 0.0
    pub.publish(twist)
    rospy.loginfo("开环轨迹完成！")

if __name__ == '__main__':
    try:
        move_square()
    except rospy.ROSInterruptException:
        pass
