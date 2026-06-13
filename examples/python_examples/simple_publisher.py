#!/usr/bin/env python3
"""
simple_publisher.py — ROS 2 Publisher Example

Publishes a counting string message to the /chatter topic every second.

Usage:
  1. Build: cd ~/ros2_ws && colcon build --packages-select my_beginner_pkg
  2. Source: source install/setup.bash
  3. Run:   ros2 run my_beginner_pkg simple_publisher

Expected output:
  [INFO] [simple_publisher]: Publishing: "Hello, ROS 2! Message count: 0"
  [INFO] [simple_publisher]: Publishing: "Hello, ROS 2! Message count: 1"
  ...
"""

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class SimplePublisher(Node):
    """
    A publisher node that sends counting string messages to /chatter.
    
    Demonstrates:
    - Creating a publisher with create_publisher()
    - Using a timer to publish at a fixed rate
    - Constructing ROS 2 message objects
    """

    def __init__(self):
        # Initialize node with the name 'simple_publisher'
        super().__init__('simple_publisher')

        # Create publisher: (MessageType, topic_name, queue_depth)
        self.publisher_ = self.create_publisher(String, 'chatter', 10)

        # Create a 1-second timer that calls timer_callback repeatedly
        self.timer = self.create_timer(1.0, self.timer_callback)

        # Message counter
        self.count = 0

        self.get_logger().info(
            'SimplePublisher started! Publishing to /chatter at 1 Hz...'
        )

    def timer_callback(self):
        """Called every 1 second to publish a new message."""
        # Create a new String message
        msg = String()
        msg.data = f'Hello, ROS 2! Message count: {self.count}'

        # Publish to /chatter topic
        self.publisher_.publish(msg)

        # Log the published message
        self.get_logger().info(f'Publishing: "{msg.data}"')

        self.count += 1


def main(args=None):
    rclpy.init(args=args)
    node = SimplePublisher()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
