# 📤 05 — Publishers & Subscribers (Python)

> **Prerequisite:** Understanding of Topics ([see guide](04_topics.md))  
> **Goal:** Write complete, working Python publisher and subscriber nodes from scratch.

---

## Table of Contents

- [Overview](#-overview)
- [Writing a Publisher Node](#-writing-a-publisher-node)
- [Writing a Subscriber Node](#-writing-a-subscriber-node)
- [Running Publisher and Subscriber Together](#-running-publisher-and-subscriber-together)
- [Custom Message Example](#-custom-message-example)
- [Two-Way Communication](#-two-way-communication)
- [Parameter Server Integration](#-parameter-server-integration)
- [Complete Working Example](#-complete-working-example)
- [Expected Output](#-expected-output)
- [Common Mistakes](#-common-mistakes)

---

## 📋 Overview

![Publisher-Subscriber Pattern](images/pub_sub_diagram.png)

In this guide you will build:

1. **`simple_publisher.py`** — Publishes a counter message to `/chatter` every second
2. **`simple_subscriber.py`** — Subscribes to `/chatter` and prints each message
3. **`turtle_controller.py`** — Controls turtlesim by publishing velocity commands

All files go into: `~/ros2_ws/src/my_beginner_pkg/my_beginner_pkg/`

---

## 📤 Writing a Publisher Node

### File: `simple_publisher.py`

```python
#!/usr/bin/env python3
"""
ROS 2 Publisher Node — Publishes a string message to /chatter topic.

Learning objectives:
- Creating a publisher with create_publisher()
- Using a timer to publish at a fixed rate
- Constructing message objects
- Understanding QoS depth parameter
"""

import rclpy
from rclpy.node import Node

# Import the message type we want to use
# std_msgs.msg.String has one field: data (a Python str)
from std_msgs.msg import String


class SimplePublisher(Node):
    """
    A publisher node that sends a counting string to /chatter every second.
    """

    def __init__(self):
        # Initialize the node with name 'simple_publisher'
        super().__init__('simple_publisher')

        # Create a publisher
        # Arguments:
        #   msg_type  : String  — the message type to publish
        #   topic     : 'chatter' — the topic name (becomes /chatter)
        #   qos_profile: 10 — queue size (how many messages to buffer)
        self.publisher_ = self.create_publisher(String, 'chatter', 10)

        # Create a timer: call `timer_callback` every 1.0 seconds
        timer_period = 1.0  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)

        # Counter to track how many messages we've sent
        self.count = 0

        self.get_logger().info('SimplePublisher started. Publishing to /chatter...')

    def timer_callback(self):
        """
        This function is called every `timer_period` seconds.
        It creates a message, fills it with data, and publishes it.
        """
        # Create a new String message object
        msg = String()

        # Fill the message's `data` field
        msg.data = f'Hello, ROS 2! Message count: {self.count}'

        # Publish the message to the /chatter topic
        self.publisher_.publish(msg)

        # Log what we published (visible in terminal)
        self.get_logger().info(f'Publishing: "{msg.data}"')

        # Increment our counter
        self.count += 1


def main(args=None):
    # Initialize ROS 2 Python client library
    rclpy.init(args=args)

    # Create the node
    publisher_node = SimplePublisher()

    # Spin the node (keep it alive, process callbacks)
    # rclpy.spin() blocks until the node is shut down (Ctrl+C)
    rclpy.spin(publisher_node)

    # Cleanup
    publisher_node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
```

### Key Concepts

| Code | Purpose |
|------|---------|
| `self.create_publisher(String, 'chatter', 10)` | Creates a publisher on `/chatter` topic with queue size 10 |
| `msg = String()` | Creates an empty message object |
| `msg.data = '...'` | Sets the message content |
| `self.publisher_.publish(msg)` | Sends the message to all subscribers |
| `self.create_timer(1.0, callback)` | Calls `callback` every 1.0 second |

---

## 📥 Writing a Subscriber Node

### File: `simple_subscriber.py`

```python
#!/usr/bin/env python3
"""
ROS 2 Subscriber Node — Listens to /chatter topic and prints messages.

Learning objectives:
- Creating a subscription with create_subscription()
- Writing a message callback function
- Accessing message fields
- Understanding the subscription lifecycle
"""

import rclpy
from rclpy.node import Node

from std_msgs.msg import String


class SimpleSubscriber(Node):
    """
    A subscriber node that listens to /chatter and logs received messages.
    """

    def __init__(self):
        # Initialize the node
        super().__init__('simple_subscriber')

        # Create a subscription
        # Arguments:
        #   msg_type    : String — what message type to expect
        #   topic       : 'chatter' — topic to subscribe to
        #   callback    : self.listener_callback — function called on new message
        #   qos_profile : 10 — queue size
        self.subscription = self.create_subscription(
            String,
            'chatter',
            self.listener_callback,
            10
        )

        # Prevent Python from garbage-collecting the subscription
        # (unnecessary in newer rclpy but good practice)
        self.subscription  # noqa: B018

        self.get_logger().info('SimpleSubscriber started. Waiting for messages on /chatter...')

    def listener_callback(self, msg):
        """
        This function is called automatically every time a new message
        arrives on the /chatter topic.

        Parameters:
            msg (std_msgs.msg.String): The received message
        """
        # Access the message data
        self.get_logger().info(f'I heard: "{msg.data}"')

        # You can process the message here
        # For example, count words:
        word_count = len(msg.data.split())
        self.get_logger().debug(f'  → Message has {word_count} words')


def main(args=None):
    rclpy.init(args=args)

    subscriber_node = SimpleSubscriber()

    # spin() keeps the node alive and processes incoming messages
    # Each time a message arrives on /chatter, listener_callback() is called
    rclpy.spin(subscriber_node)

    subscriber_node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
```

---

## ▶️ Running Publisher and Subscriber Together

### Step 1 — Register both nodes in `setup.py`

```python
entry_points={
    'console_scripts': [
        'simple_publisher = my_beginner_pkg.simple_publisher:main',
        'simple_subscriber = my_beginner_pkg.simple_subscriber:main',
        'minimal_node = my_beginner_pkg.minimal_node:main',
    ],
},
```

### Step 2 — Build and source
```bash
cd ~/ros2_ws
colcon build --packages-select my_beginner_pkg
source install/setup.bash
```

### Step 3 — Run the publisher (Terminal 1)
```bash
ros2 run my_beginner_pkg simple_publisher
```
**Output:**
```
[INFO] [1234567890.000] [simple_publisher]: SimplePublisher started. Publishing to /chatter...
[INFO] [1234567890.100] [simple_publisher]: Publishing: "Hello, ROS 2! Message count: 0"
[INFO] [1234567891.100] [simple_publisher]: Publishing: "Hello, ROS 2! Message count: 1"
[INFO] [1234567892.100] [simple_publisher]: Publishing: "Hello, ROS 2! Message count: 2"
```

### Step 4 — Run the subscriber (Terminal 2)
```bash
source ~/ros2_ws/install/setup.bash  # Source in the new terminal!
ros2 run my_beginner_pkg simple_subscriber
```
**Output:**
```
[INFO] [1234567890.000] [simple_subscriber]: SimpleSubscriber started. Waiting for messages...
[INFO] [1234567891.105] [simple_subscriber]: I heard: "Hello, ROS 2! Message count: 1"
[INFO] [1234567892.105] [simple_subscriber]: I heard: "Hello, ROS 2! Message count: 2"
[INFO] [1234567893.105] [simple_subscriber]: I heard: "Hello, ROS 2! Message count: 3"
```

### Step 5 — Verify with CLI (Terminal 3)
```bash
# List active topics
ros2 topic list

# Echo the topic
ros2 topic echo /chatter

# Check topic info
ros2 topic info /chatter
```

---

## 🐢 Turtle Controller — Real-World Example

This node controls turtlesim by publishing velocity commands:

### File: `turtle_controller.py`

```python
#!/usr/bin/env python3
"""
Turtle Controller — Makes the turtle move in a circular pattern.

This demonstrates publishing to geometry_msgs/msg/Twist,
which is the standard velocity command for most ROS 2 robots.
"""

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import math


class TurtleController(Node):
    """Controls turtlesim by publishing to /turtle1/cmd_vel."""

    def __init__(self):
        super().__init__('turtle_controller')

        # Publisher for velocity commands
        # Topic: /turtle1/cmd_vel
        # Message type: geometry_msgs/msg/Twist
        self.publisher_ = self.create_publisher(
            Twist,
            '/turtle1/cmd_vel',
            10
        )

        # Timer: send commands at 10 Hz (every 0.1 seconds)
        self.timer = self.create_timer(0.1, self.move_turtle)

        # Time tracker for creating patterns
        self.t = 0.0

        self.get_logger().info('TurtleController started! Make sure turtlesim is running.')

    def move_turtle(self):
        """
        Publish velocity command to make turtle move in a circle.

        Twist message fields:
          linear.x  = forward/backward velocity (m/s)
          linear.y  = left/right velocity (m/s)   [rarely used for ground robots]
          linear.z  = up/down velocity (m/s)       [for drones/submarines]
          angular.x = roll rate (rad/s)             [rarely used]
          angular.y = pitch rate (rad/s)            [rarely used]
          angular.z = yaw/turn rate (rad/s)         [most important for ground robots!]
        """
        cmd = Twist()

        # Circular motion: constant linear speed + constant angular speed
        cmd.linear.x = 2.0   # Move forward at 2.0 m/s
        cmd.angular.z = 1.0  # Turn at 1.0 rad/s

        # Publish the command
        self.publisher_.publish(cmd)

        self.t += 0.1

    def stop_turtle(self):
        """Stop the turtle by publishing zero velocities."""
        stop_cmd = Twist()
        # All fields default to 0.0, so this stops all motion
        self.publisher_.publish(stop_cmd)
        self.get_logger().info('Turtle stopped.')


def main(args=None):
    rclpy.init(args=args)
    controller = TurtleController()

    try:
        rclpy.spin(controller)
    except KeyboardInterrupt:
        # Stop the turtle when Ctrl+C is pressed
        controller.stop_turtle()
    finally:
        controller.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
```

### Running the Turtle Controller

**Terminal 1 — Start turtlesim:**
```bash
ros2 run turtlesim turtlesim_node
```

**Terminal 2 — Start the controller:**
```bash
ros2 run my_beginner_pkg turtle_controller
```

The turtle will start moving in a circle! 🐢

---

## 🔄 Two-Way Communication

A single node can be BOTH a publisher and subscriber:

```python
class EchoNode(Node):
    """Receives messages and re-publishes them with a prefix."""

    def __init__(self):
        super().__init__('echo_node')

        # Subscribe to input topic
        self.subscription = self.create_subscription(
            String, 'input', self.callback, 10)

        # Publish to output topic
        self.publisher = self.create_publisher(
            String, 'output', 10)

    def callback(self, msg):
        # Create new message with modified data
        response = String()
        response.data = f'ECHO: {msg.data}'
        self.publisher.publish(response)
        self.get_logger().info(f'Echoed: {response.data}')
```

---

## ✅ Expected Output

When both nodes are running correctly:

```
Terminal 1 (Publisher):                    Terminal 2 (Subscriber):
─────────────────────────────────          ────────────────────────────────
[simple_publisher]: Publishing:            [simple_subscriber]: I heard:
  "Hello, ROS 2! Message count: 0"          "Hello, ROS 2! Message count: 0"
[simple_publisher]: Publishing:            [simple_subscriber]: I heard:
  "Hello, ROS 2! Message count: 1"          "Hello, ROS 2! Message count: 1"
```

---

## ⚠️ Common Mistakes

| Mistake | Symptom | Fix |
|---------|---------|-----|
| Forgetting to build | `No executable found` | Run `colcon build` after any change |
| Forgetting to source | `Package not found` | Run `source install/setup.bash` |
| Wrong topic name | No messages received | Check spelling with `ros2 topic list` |
| Mismatched message type | Runtime error | Ensure pub and sub use identical types |
| Missing entry_point | `No executable found` | Add node to `setup.py` entry_points |
| `print()` instead of `self.get_logger()` | Logs not captured | Always use `self.get_logger().info()` |

---

## ⏭️ Next Steps

See your nodes in action with the turtlesim simulator:

👉 **[06 — Turtlesim](06_turtlesim.md)**

---

*[← Back to README](../README.md)*
