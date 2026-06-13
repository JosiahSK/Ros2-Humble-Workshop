#!/usr/bin/env python3
"""
minimal_node.py — The Simplest Possible ROS 2 Node

A template/starting point for creating new ROS 2 nodes.

Usage:
  1. Build: cd ~/ros2_ws && colcon build --packages-select my_beginner_pkg
  2. Source: source install/setup.bash
  3. Run:   ros2 run my_beginner_pkg minimal_node

Expected output:
  [INFO] [minimal_node]: Hello from MinimalNode!
  [INFO] [minimal_node]: Node is alive and running...
  (repeats every second)
"""

import rclpy
from rclpy.node import Node


class MinimalNode(Node):
    """
    A minimal ROS 2 node. Use this as a starting template.
    
    All ROS 2 Python nodes:
    1. Import rclpy and rclpy.node.Node
    2. Create a class that inherits from Node
    3. Call super().__init__('node_name') with a unique name
    4. Define a main() function that initializes, spins, and shuts down
    """

    def __init__(self):
        # REQUIRED: Call parent constructor with the node name
        # This name appears in `ros2 node list` as /minimal_node
        super().__init__('minimal_node')

        # Log a message at INFO level
        self.get_logger().info('Hello from MinimalNode! 🤖')

        # Create a 1-second repeating timer
        self.timer = self.create_timer(1.0, self.timer_callback)

    def timer_callback(self):
        """Called every 1 second by the timer."""
        self.get_logger().info('Node is alive and running...')


def main(args=None):
    """
    Standard entry point for ROS 2 Python nodes.
    
    Steps:
    1. rclpy.init()   — Initialize ROS 2 communication
    2. create node    — Instantiate your node class
    3. rclpy.spin()   — Keep node alive (blocks here until Ctrl+C)
    4. destroy_node() — Clean up node resources
    5. rclpy.shutdown() — Shutdown ROS 2 communication
    """
    # Step 1: Initialize
    rclpy.init(args=args)

    # Step 2: Create node
    node = MinimalNode()

    # Step 3: Spin (blocks until Ctrl+C)
    rclpy.spin(node)

    # Step 4 & 5: Cleanup
    node.destroy_node()
    rclpy.shutdown()


# This allows the script to be run directly OR via ros2 run
if __name__ == '__main__':
    main()
