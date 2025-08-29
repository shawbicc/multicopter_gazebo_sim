import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import tkinter as tk
import threading

class TeleopNode(Node):
    def __init__(self):
        super().__init__('teleop_tk_node')
        self.publisher_ = self.create_publisher(Twist, '/X4/cmd_vel', 10)
        self.twist = Twist()

    def publish_cmd(self):
        self.publisher_.publish(self.twist)
        self.get_logger().info(f'Publishing: {self.twist}')

    def set_twist(self, lx=0.0, ly=0.0, lz=0.0, ax=0.0, ay=0.0, az=0.0):
        self.twist.linear.x = lx
        self.twist.linear.y = ly
        self.twist.linear.z = lz
        self.twist.angular.x = ax
        self.twist.angular.y = ay
        self.twist.angular.z = az
        self.publish_cmd()

class TeleopApp:
    def __init__(self, node):
        self.node = node
        self.root = tk.Tk()
        self.root.title("ROS2 Quadcopter Teleop")
        self.root.geometry("400x200")

        label = tk.Label(self.root, text="Use W/A/S/D, X, ↑, ↓ keys to control the quadcopter", font=("Arial", 12))
        label.pack(pady=40)

        # Bind key events
        self.root.bind("<KeyPress>", self.key_pressed)

    def key_pressed(self, event):
        key = event.keysym.upper()
        if key == "W":
            self.node.set_twist(lx=1.0)
        elif key == "X":
            self.node.set_twist(lx=-1.0)
        elif key == "A":
            self.node.set_twist(az=1.0)
        elif key == "D":
            self.node.set_twist(az=-1.0)
        elif key == "S":
            self.node.set_twist()  # stop
        elif key == "UP":
            self.node.set_twist(lz=1.0)
        elif key == "DOWN":
            self.node.set_twist(lz=-1.0)

    def run(self):
        self.root.mainloop()

def ros_spin(node):
    rclpy.spin(node)

def main():
    rclpy.init()
    node = TeleopNode()

    # Run ROS2 spin in background
    ros_thread = threading.Thread(target=ros_spin, args=(node,), daemon=True)
    ros_thread.start()

    # Run tkinter app
    app = TeleopApp(node)
    app.run()

    # Shutdown
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()
