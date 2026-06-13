# 📡 04 — ROS 2 Topics

> **Prerequisite:** Understanding of ROS 2 Nodes ([see guide](03_nodes.md))  
> **Key Concept:** Topics enable asynchronous, many-to-many communication between nodes.

---

## Table of Contents

- [What is a Topic?](#-what-is-a-topic)
- [The Publisher-Subscriber Model](#-the-publisher-subscriber-model)
- [Message Types](#-message-types)
- [Common Message Types](#-common-message-types)
- [Topic Naming Conventions](#-topic-naming-conventions)
- [Working with Topics via CLI](#️-working-with-topics-via-cli)
- [Topic QoS (Quality of Service)](#-topic-qos-quality-of-service)
- [Topic vs Service vs Action](#-topic-vs-service-vs-action)

---

## 🤔 What is a Topic?

A **topic** is a named communication channel over which nodes exchange messages.

Think of a topic like a **radio station**:
- 📻 The **radio station** = the topic name (e.g., `/turtle1/pose`)
- 🎙️ The **broadcaster** = the publisher node
- 👂 The **listener** = the subscriber node(s)
- 🎵 The **broadcast content** = the message data

Key properties of topics:
- **Named:** Every topic has a unique name (e.g., `/chatter`, `/cmd_vel`)
- **Typed:** Topics carry a specific message type (e.g., `String`, `Twist`, `Image`)
- **Asynchronous:** Publishers don't wait for subscribers to receive data
- **Many-to-many:** Multiple publishers and subscribers can use the same topic

---

## 🔄 The Publisher-Subscriber Model

![Publisher-Subscriber Pattern](images/pub_sub_diagram.png)

```
                     Topic: /sensor_data
                     (Type: sensor_msgs/msg/LaserScan)
                            │
┌──────────────┐            │            ┌───────────────────┐
│ LIDAR Sensor │ ──publish──▶            │  Mapping Node     │
│    Node      │                         │  (subscriber)     │
└──────────────┘                         └───────────────────┘
                                         ┌───────────────────┐
                                         │  Obstacle Avoid   │
                                         │  Node (subscriber)│
                                         └───────────────────┘
```

**How it works:**
1. A **publisher** sends data to a named topic at some frequency
2. Any number of **subscribers** listening on that topic receive the data automatically
3. The publisher does NOT know or care how many subscribers there are
4. Subscribers do NOT know which publisher sent the data

---

## 📨 Message Types

Every topic must have a specific **message type**. Messages are defined in `.msg` files and compiled into Python/C++ code.

### Message Type Naming Format
```
package_name/msg/MessageName

Examples:
  std_msgs/msg/String
  geometry_msgs/msg/Twist
  sensor_msgs/msg/Image
  nav_msgs/msg/Odometry
```

### Viewing a message structure
```bash
# See the fields of a message type
ros2 interface show std_msgs/msg/String
```
**Output:**
```
# This was originally provided as an example message.
# It is deprecated as of Foxy
# It is recommended to create your own semantically meaningful message.
# However we will continue to provide it to keep backwards compatibility.

string data
```

```bash
ros2 interface show geometry_msgs/msg/Twist
```
**Output:**
```
# This expresses velocity in free space broken into its linear and angular parts.

Vector3  linear
	float64 x
	float64 y
	float64 z
Vector3  angular
	float64 x
	float64 y
	float64 z
```

---

## 📦 Common Message Types

### `std_msgs` — Standard Messages

| Type | Description | Fields | Usage |
|------|-------------|--------|-------|
| `std_msgs/msg/String` | Text string | `data: string` | Debug messages, commands |
| `std_msgs/msg/Int32` | 32-bit integer | `data: int32` | Counters, IDs |
| `std_msgs/msg/Float64` | 64-bit float | `data: float64` | Sensor readings |
| `std_msgs/msg/Bool` | Boolean | `data: bool` | Flags, states |
| `std_msgs/msg/Header` | Timestamp + frame | `stamp, frame_id` | Metadata for other msgs |

### `geometry_msgs` — Geometric Types

| Type | Description | Key Fields | Usage |
|------|-------------|-----------|-------|
| `geometry_msgs/msg/Twist` | Velocity | `linear.x, angular.z` | **Robot movement commands** |
| `geometry_msgs/msg/Pose` | Position + orientation | `position, orientation` | Robot pose |
| `geometry_msgs/msg/Point` | 3D point | `x, y, z` | Coordinates |
| `geometry_msgs/msg/Vector3` | 3D vector | `x, y, z` | Velocities, forces |

### `sensor_msgs` — Sensor Data

| Type | Description | Usage |
|------|-------------|-------|
| `sensor_msgs/msg/Image` | Camera image | Vision processing |
| `sensor_msgs/msg/LaserScan` | LIDAR scan data | Mapping, obstacle avoidance |
| `sensor_msgs/msg/Imu` | IMU readings | Orientation, acceleration |
| `sensor_msgs/msg/JointState` | Joint positions/velocities | Robot arm control |
| `sensor_msgs/msg/PointCloud2` | 3D point cloud | 3D mapping |

### `nav_msgs` — Navigation

| Type | Description | Usage |
|------|-------------|-------|
| `nav_msgs/msg/Odometry` | Robot pose + velocity | Localization |
| `nav_msgs/msg/OccupancyGrid` | 2D map | Navigation mapping |
| `nav_msgs/msg/Path` | Sequence of poses | Path planning |

---

## 📛 Topic Naming Conventions

Topics follow a hierarchical naming scheme:

```
/topic_name                    ← Root namespace topic
/robot_name/topic_name         ← Robot-specific topic
/robot_name/sensor/topic_name  ← Sensor-specific topic
```

### Examples
```
/chatter                    ← Simple string messages
/cmd_vel                    ← Velocity commands for a robot
/turtle1/cmd_vel            ← Velocity commands for turtle1 in turtlesim
/turtle1/pose               ← Pose of turtle1
/camera/image_raw           ← Raw camera image
/scan                       ← LIDAR scan data
/odom                       ← Odometry data
/rosout                     ← ROS logging topic
```

> 💡 **Convention:** Use `snake_case` for topic names. Start with `/` for absolute names.

---

## ⌨️ Working with Topics via CLI

With some nodes running (e.g., turtlesim), try these commands:

### List all active topics
```bash
ros2 topic list
```
**Output (with turtlesim running):**
```
/parameter_events
/rosout
/turtle1/cmd_vel
/turtle1/color_sensor
/turtle1/pose
```

### List topics with message types
```bash
ros2 topic list -t
```
**Output:**
```
/parameter_events [rcl_interfaces/msg/ParameterEvent]
/rosout [rcl_interfaces/msg/Log]
/turtle1/cmd_vel [geometry_msgs/msg/Twist]
/turtle1/color_sensor [turtlesim/msg/Color]
/turtle1/pose [turtlesim/msg/Pose]
```

### Show topic information
```bash
ros2 topic info /turtle1/cmd_vel
```
**Output:**
```
Type: geometry_msgs/msg/Twist
Publisher count: 1
Subscription count: 1
```

### Echo (print) messages on a topic
```bash
ros2 topic echo /turtle1/pose
```
**Output:**
```
x: 5.544444561004639
y: 5.544444561004639
theta: 0.0
linear_velocity: 0.0
angular_velocity: 0.0
---
```

### Publish a message manually from CLI
```bash
# One-shot publish
ros2 topic pub --once /turtle1/cmd_vel geometry_msgs/msg/Twist \
  "{linear: {x: 2.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 1.8}}"

# Publish at 1 Hz continuously
ros2 topic pub --rate 1 /turtle1/cmd_vel geometry_msgs/msg/Twist \
  "{linear: {x: 2.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 1.8}}"
```

### Measure topic frequency
```bash
ros2 topic hz /turtle1/pose
```
**Output:**
```
average rate: 62.512
	min: 0.014s max: 0.017s std dev: 0.00044s window: 64
```

### Measure topic bandwidth
```bash
ros2 topic bw /turtle1/pose
```
**Output:**
```
Subscribed to [/turtle1/pose]
1.73 KB/s from 62 messages
	Message size mean: 28.00 B min: 28.00 B max: 28.00 B
```

---

## 🎯 Topic QoS (Quality of Service)

ROS 2 topics support **QoS (Quality of Service)** policies that control how messages are delivered. This is a major improvement over ROS 1.

### Key QoS Settings

| Setting | Options | Use Case |
|---------|---------|---------|
| **Reliability** | `RELIABLE`, `BEST_EFFORT` | RELIABLE for commands, BEST_EFFORT for sensor data |
| **Durability** | `VOLATILE`, `TRANSIENT_LOCAL` | TRANSIENT_LOCAL to receive last message upon subscription |
| **History** | `KEEP_LAST(n)`, `KEEP_ALL` | How many messages to buffer |
| **Deadline** | Duration | Maximum expected delay between messages |

### Example QoS in Python
```python
from rclpy.qos import QoSProfile, ReliabilityPolicy, DurabilityPolicy

qos = QoSProfile(
    reliability=ReliabilityPolicy.BEST_EFFORT,
    durability=DurabilityPolicy.VOLATILE,
    depth=10
)

self.publisher_ = self.create_publisher(String, 'chatter', qos)
```

> 💡 For beginners, the default QoS (depth=10) works fine for most cases.

---

## ⚖️ Topic vs Service vs Action

| Feature | Topic | Service | Action |
|---------|-------|---------|--------|
| **Pattern** | Publish/Subscribe | Request/Response | Goal/Feedback/Result |
| **Direction** | One-way | Two-way | Two-way with feedback |
| **Timing** | Continuous stream | One-shot | Long-running tasks |
| **Latency** | Low | Medium | Variable |
| **Best for** | Sensor data, commands | Queries, configuration | Navigation, manipulation |
| **Example** | `/scan`, `/cmd_vel` | `/set_bool`, `/get_map` | `/navigate_to_pose` |

---

## ⏭️ Next Steps

Now write your own publisher and subscriber:

👉 **[05 — Publishers & Subscribers](05_pub_sub.md)**

---

*[← Back to README](../README.md)*
