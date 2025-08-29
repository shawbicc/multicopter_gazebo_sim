import sys
import termios
import tty
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


def get_key():
    """Capture a single keypress from stdin (non-blocking)."""
    tty.setraw(sys.stdin.fileno())
    key = sys.stdin.read(1)
    termios.tcsetattr(sys.stdin, termios.TCSADRAIN, termios.tcgetattr(sys.stdin))
    return key


class TeleopNode(Node):
    def __init__(self):
        super().__init__('teleop_node')
        self.publisher_ = self.create_publisher(Twist, 'cmd_vel', 10)
        self.get_logger().info("Teleop started. Use WASD keys to move, 'q' to quit.")

    def run(self):
        twist = Twist()
        while rclpy.ok():
            key = get_key()
            if key == 'w':
                twist.linear.x = 1.0
                twist.angular.z = 0.0
            elif key == 's':
                twist.linear.x = -1.0
                twist.angular.z = 0.0
            elif key == 'a':
                twist.linear.x = 0.0
                twist.angular.z = 1.0
            elif key == 'd':
                twist.linear.x = 0.0
                twist.angular.z = -1.0
            elif key == 'q':
                self.get_logger().info("Quitting teleop...")
                break
            else:
                twist.linear.x = 0.0
                twist.angular.z = 0.0

            self.publisher_.publish(twist)


def main(args=None):
    rclpy.init(args=args)
    node = TeleopNode()
    try:
        node.run()
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
