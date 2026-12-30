import rospy
import math
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose

class ClosedLoopSquare:
    def __init__(self):
        rospy.init_node('closed_loop_square', anonymous=True)
        self.pub = rospy.Publisher('/turtle1/cmd_vel', Twist, queue_size=10)
        rospy.Subscriber('/turtle1/pose', Pose, self.pose_callback)
        self.pose = None

    def pose_callback(self, msg):
        self.pose = msg

    def goto_point(self, target_x, target_y):
        twist = Twist()
        rate = rospy.Rate(20)

        while not rospy.is_shutdown():
            if self.pose is None:
                rate.sleep()
                continue

            dx = target_x - self.pose.x
            dy = target_y - self.pose.y
            dist = math.sqrt(dx*dx + dy*dy)

            if dist < 0.1:         # 距离误差小于 0.1 认为到达
                break

            target_theta = math.atan2(dy, dx)          # 目标方向角度
            
            angle_diff = target_theta - self.pose.theta           # 角度差，归一化到 [-pi, pi]
            angle_diff = math.atan2(math.sin(angle_diff), math.cos(angle_diff))

            twist.linear.x = min(2.0, 1.5 * dist)        # 比例控制
            twist.angular.z = 3.0 * angle_diff

            self.pub.publish(twist)
            rate.sleep()

        twist.linear.x = 0.0        # 到达后停止
        twist.angular.z = 0.0
        self.pub.publish(twist)

    def run(self):
        rospy.sleep(1.0)
        points = [(8.0, 5.5), (8.0, 8.5), (5.5, 8.5), (5.5, 5.5), (8.0, 5.5)]        # 假设从(5.5,5.5)附近出发，定义四个顶点
        for i, (x, y) in enumerate(points[:-1]):
            rospy.loginfo(f"前往目标点 {i+1}: ({x}, {y})")
            self.goto_point(x, y)
        rospy.loginfo("闭环轨迹完成！")

if __name__ == '__main__':
    try:
        node = ClosedLoopSquare()
        node.run()
    except rospy.ROSInterruptException:
        pass
