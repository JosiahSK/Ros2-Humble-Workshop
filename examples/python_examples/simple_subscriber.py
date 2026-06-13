#!/usr/bin/env python3
"""
simple_subscriber.py — ROS 2 Subscriber Example

Subscribes to the /chatter topic and prints received messages.

Usage:
  1. Build: cd ~/ros2_ws && colcon build --packages-select my_beginner_pkg
  2. Source: source install/setup.bash
  3. Run:   ros2 run my_beginner_pkg simple_subscriber

Run simultaneously with simple_publisher to see communication!

Expected output:
  [INFO] [simple_subscriber]: I heard: "Hello, ROS 2! Message count: 0"
  [INFO] [simple_subscriber]: I heard: "Hello, ROS 2! Message count: 1"
  ...
"""

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class SimpleSubscriber(Node):
    """
    A subscriber node that listens to /chatter and logs messages.
    
    Demonstrates:
    - Creating a subscription with create_subscription()
    - Writing message callback functions
    - Accessing message fields
    """

    def __init__(self):
        # Initialize node with name 'simple_subscriber'
        super().__init__('simple_subscriber')

        # Create subscription: (MessageType, topic_name, callback_fn, queue_depth)
        self.subscription = self.create_subscription(
            String,
            'chatter',
            self.listener_callback,
            10
        )

        self.get_logger().info(
            'SimpleSubscriber started! Waiting for messages on /chatter...'
        )

        # Track received message count
        self.received_count = 0

    def listener_callback(self, msg):
        """
        Called automatically whenever a new message arrives on /chatter.
        
        Args:
            msg (std_msgs.msg.String): The received message object
        """
        self.received_count += 1

        # Access the message data field
        self.get_logger().info(
            f'I heard: "{msg.data}" (#{self.received_count})'
        )


def main(args=None):
    rclpy.init(args=args)
    node = SimpleSubscriber()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
