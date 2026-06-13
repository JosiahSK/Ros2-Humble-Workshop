"""
talker_listener.launch.py — ROS 2 Launch File Example

A launch file that starts TWO nodes simultaneously:
  1. demo_nodes_cpp/talker   — publishes "Hello World" messages
  2. demo_nodes_py/listener  — subscribes and prints those messages

Usage:
  ros2 launch my_beginner_pkg talker_listener.launch.py

Expected output (from both nodes):
  [talker]: Publishing: 'Hello World: 1'
  [listener]: I heard: [Hello World: 1]

What is a launch file?
  Instead of starting each node in a separate terminal, a launch file
  lets you start multiple nodes with a single command. Launch files
  are written in Python and placed in the launch/ directory.

Learn more: https://docs.ros.org/en/humble/Tutorials/Intermediate/Launch/Launch-Main.html
"""

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    """
    This function is REQUIRED by ROS 2 launch system.
    It must return a LaunchDescription object containing all nodes to start.
    """
    return LaunchDescription([

        # Node 1: The C++ talker (publisher)
        Node(
            package='demo_nodes_cpp',     # Package name
            executable='talker',           # Executable name (from setup.py/CMakeLists)
            name='talker',                 # Node name (overrides default)
            output='screen',              # Print output to terminal
        ),

        # Node 2: The Python listener (subscriber)
        Node(
            package='demo_nodes_py',
            executable='listener',
            name='listener',
            output='screen',
        ),

    ])
