# 🔵 03 — ROS 2 Nodes

> **Prerequisite:** Workspace created ([see guide](02_workspace_setup.md))  
> **Key Concept:** Nodes are the fundamental building blocks of any ROS 2 system.

---

## Table of Contents

- [What is a ROS 2 Node?](#-what-is-a-ros-2-node)
- [ROS 2 Architecture Overview](#-ros-2-architecture-overview)
- [Your First Node (Python)](#-your-first-node-python)
- [Node Anatomy Explained](#-node-anatomy-explained)
- [Running a Node](#-running-a-node)
- [Inspecting Running Nodes](#-inspecting-running-nodes)
- [Multiple Nodes](#-multiple-nodes)
- [Node Lifecycle](#-node-lifecycle)
- [Best Practices](#-best-practices)

---

## 🤔 What is a ROS 2 Node?

A **node** is a single executable process that performs a specific computation or task. Think of nodes like specialized workers in a factory:

```
🏭 Robot System (Factory)
  ├── 📷 Camera Node          → Captures and processes images
  ├── 🧠 Path Planning Node   → Calculates where the robot should go
  ├── ⚡ Motor Control Node   → Sends commands to motors
  ├── 🌡️ Sensor Node          → Reads temperature, pressure, etc.
  └── 🖥️ GUI Node             → Displays status to the operator
```

### Key Characteristics of Nodes

| Property | Description |
|----------|-------------|
| **Single responsibility** | Each node does ONE thing well |
| **Independently runnable** | Nodes run as separate processes |
| **Communicate via topics** | Nodes share data through topics, services, or actions |
| **Named** | Every node has a unique name (e.g., `/my_node`) |
| **Language-agnostic** | Nodes can be written in Python, C++, or any language with ROS 2 client library support |

---

## 🏗️ ROS 2 Architecture Overview

![ROS 2 Architecture](images/ros2_architecture.png)

ROS 2 uses **DDS (Data Distribution Service)** as its middleware. This is what actually transmits data between nodes.

```
┌────────────────────────────────────────────────────────────┐
│                     Your Application                       │
│   ┌──────────────┐    Topics     ┌──────────────────────┐  │
│   │   Node A     │ ─────────────▶│      Node B          │  │
│   │  (Publisher) │               │    (Subscriber)      │  │
│   └──────────────┘               └──────────────────────┘  │
│              │                           │                  │
│   ┌──────────────────────────────────────────────────────┐ │
│   │           ROS 2 Middleware (DDS/RTPS)                │ │
│   └──────────────────────────────────────────────────────┘ │
└────────────────────────────────────────────────────────────┘
```

---

## 🐍 Your First Node (Python)

Let's write a minimal ROS 2 node. Navigate to your package:

```bash
cd ~/ros2_ws/src/my_beginner_pkg/my_beginner_pkg/
```

Create a file called `minimal_node.py`:

```python
#!/usr/bin/env python3
"""
Minimal ROS 2 Node — The simplest possible node.

This node:
1. Initializes ROS 2
2. Creates a node with the name 'minimal_node'
3. Logs a message
4. Spins (waits for callbacks)
5. Cleans up when shut down
"""

import rclpy                      # ROS 2 Python client library
from rclpy.node import Node       # The Node base class


class MinimalNode(Node):
    """A minimal ROS 2 node that just logs a greeting."""

    def __init__(self):
        # Call the parent Node class constructor with the node name
        # Node name: 'minimal_node' — appears in `ros2 node list`
        super().__init__('minimal_node')

        # Log an info message (appears in terminal output)
        self.get_logger().info('Hello from MinimalNode! 🤖')

        # Create a timer that calls `timer_callback` every 1.0 seconds
        self.timer = self.create_timer(1.0, self.timer_callback)

    def timer_callback(self):
        """Called every 1 second by the timer."""
        self.get_logger().info('Node is alive and running...')


def main(args=None):
    """Entry point for the node."""
    # 1. Initialize ROS 2 communication
    rclpy.init(args=args)

    # 2. Create an instance of our node
    node = MinimalNode()

    # 3. Keep the node running (handles callbacks, timers, subscriptions)
    rclpy.spin(node)

    # 4. Clean up when the node is shut down (Ctrl+C)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
```

### Register the node in `setup.py`

Open `~/ros2_ws/src/my_beginner_pkg/setup.py` and add the entry point:

```python
entry_points={
    'console_scripts': [
        'minimal_node = my_beginner_pkg.minimal_node:main',
        #   ↑ executable name    ↑ module path         ↑ function
    ],
},
```

---

## 🧬 Node Anatomy Explained

```python
class MinimalNode(Node):    # ← Inherits from rclpy.node.Node
    def __init__(self):
        super().__init__('minimal_node')  # ← Node name (must be unique)
        #                  ↑
        #           This is the name shown by `ros2 node list`
```

### Core Node Methods

| Method | Purpose | Example |
|--------|---------|---------|
| `self.get_logger().info(msg)` | Log informational message | `self.get_logger().info('Started')` |
| `self.get_logger().warn(msg)` | Log warning | `self.get_logger().warn('Low battery')` |
| `self.get_logger().error(msg)` | Log error | `self.get_logger().error('Sensor failed')` |
| `self.create_timer(period, cb)` | Call function repeatedly | `self.create_timer(0.5, self.my_callback)` |
| `self.create_publisher(...)` | Create a publisher | See Topics guide |
| `self.create_subscription(...)` | Create a subscriber | See Topics guide |
| `self.get_name()` | Get node name | Returns `'minimal_node'` |
| `self.get_namespace()` | Get namespace | Returns `'/'` by default |

### Logging Levels

```python
self.get_logger().debug('Very detailed info — disabled by default')
self.get_logger().info('Normal operation information')
self.get_logger().warn('Something unexpected but non-fatal')
self.get_logger().error('An error occurred')
self.get_logger().fatal('Critical failure — node may crash')
```

---

## ▶️ Running a Node

### Build the package first
```bash
cd ~/ros2_ws
colcon build --packages-select my_beginner_pkg
source install/setup.bash
```

### Run the node
```bash
ros2 run my_beginner_pkg minimal_node
```

**Expected output:**
```
[INFO] [1234567890.123456789] [minimal_node]: Hello from MinimalNode! 🤖
[INFO] [1234567890.223456789] [minimal_node]: Node is alive and running...
[INFO] [1234567890.323456789] [minimal_node]: Node is alive and running...
[INFO] [1234567890.423456789] [minimal_node]: Node is alive and running...
```

The format of each log line:
```
[LEVEL] [timestamp.nanoseconds] [node_name]: message
```

Press `Ctrl+C` to stop.

### Running with a custom node name (remapping)
```bash
ros2 run my_beginner_pkg minimal_node --ros-args --remap __node:=my_custom_name
```

---

## 🔍 Inspecting Running Nodes

While your node is running, open a **new terminal** and try these commands:

### List all running nodes
```bash
ros2 node list
```
**Output:**
```
/minimal_node
```

### Get detailed info about a node
```bash
ros2 node info /minimal_node
```
**Output:**
```
/minimal_node
  Subscribers:
    /parameter_events: rcl_interfaces/msg/ParameterEvent
  Publishers:
    /parameter_events: rcl_interfaces/msg/ParameterEvent
    /rosout: rcl_interfaces/msg/Log
  Service Servers:
    /minimal_node/describe_parameters: rcl_interfaces/srv/DescribeParameters
    /minimal_node/get_parameter_types: rcl_interfaces/srv/GetParameterTypes
    /minimal_node/get_parameters: rcl_interfaces/srv/GetParameters
    /minimal_node/list_parameters: rcl_interfaces/srv/ListParameters
    /minimal_node/set_parameters: rcl_interfaces/srv/SetParameters
    /minimal_node/set_parameters_atomically: rcl_interfaces/srv/SetParametersAtomically
  Action Servers:

  Action Clients:
```

> 💡 Every node automatically gets parameter services — this is built into the ROS 2 Node class!

---

## 🔀 Multiple Nodes

You can run multiple nodes simultaneously. Each needs a unique name:

### Terminal 1:
```bash
ros2 run my_beginner_pkg minimal_node
```

### Terminal 2 (using name remapping):
```bash
ros2 run my_beginner_pkg minimal_node --ros-args --remap __node:=minimal_node_2
```

### Terminal 3 — Check both are running:
```bash
ros2 node list
```
**Output:**
```
/minimal_node
/minimal_node_2
```

---

## 🔄 Node Lifecycle

ROS 2 supports **Managed Nodes** (Lifecycle Nodes) with explicit state transitions:

```
Unconfigured
    │ configure()
    ▼
  Inactive
    │ activate()
    ▼
  Active  ←── Normal operation (publishing, subscribing)
    │ deactivate()
    ▼
  Inactive
    │ cleanup()
    ▼
Unconfigured
    │ shutdown()
    ▼
 Finalized
```

> 💡 For beginners, you don't need lifecycle nodes. They're useful for safety-critical systems where you need precise control over startup and shutdown sequences.

---

## ✅ Best Practices

1. **One responsibility per node** — A node should do one thing well
2. **Use descriptive node names** — `/camera_driver`, not `/node1`
3. **Always call `rclpy.shutdown()`** — Ensures clean resource release
4. **Use the logger** — Never use `print()` in ROS 2 nodes; use `self.get_logger().info()`
5. **Handle exceptions in callbacks** — Uncaught exceptions in callbacks can crash your node

---

## ⏭️ Next Steps

Now learn how nodes communicate:

👉 **[04 — Topics](04_topics.md)**

---

*[← Back to README](../README.md)*
