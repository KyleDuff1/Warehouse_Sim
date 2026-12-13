import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from transforms3d.euler import quat2euler
from nav_msgs.msg import Odometry

class RobotInterface(Node):
    def __init__(self):
        super().__init__('robot_interface')

        self.publisher = self.create_publisher(
            Twist,
            '/model/tugbot/cmd_vel',
            10
        )

        self.subscription = self.create_subscription(
            Odometry,
            '/model/tugbot/odometry',
            self.odometry_callback,
            10
        )

        self.x = None
        self.y = None
        self.z = None
        self.yaw = None

        self.linear_velocity = 0.0
        self.angular_velocity = 0.0

    def connect(self):
        if not rclpy.ok():
            rclpy.init(args=None)

        robot = RobotConnection()

        print("Connected to robot.")

    def disconnect(self):
        self.stop

        self.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()

        print("Disconnected from robot.")

    def send_velocity(self, velocity, angular_velocity):
        command = Twist()

        command.linear.x = velocity
        command.angular.z = angular_velocity

        self.publisher.publish(command)

    def stop(self):
        self.send_velocity(0.0, 0.0)

    def get_position(self):
        return self.x, self.y, self.z, self.yaw

    def get_velocity(self):
        return self.linear_velocity, self.angular_velocity

    def get_orientation(self):
        return self.yaw

    def odometry_callback(self, msg):
        self.x = msg.pose.pose.position.x
        self.y = msg.pose.pose.position.y
        self.z = msg.pose.pose.position.z

        orientation_q = msg.pose.pose.orientation
        _, _, self.yaw = quat2euler(
            [orientation_q.w, orientation_q.x, orientation_q.y, orientation_q.z]
        )

        self.linear_velocity = msg.twist.twist.linear.x
        self.angular_velocity = msg.twist.twist.angular.z