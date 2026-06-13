# ⌨️ 08 — ROS 2 CLI Command Reference

> **The complete reference guide to ROS 2 command-line tools**  
> All commands assume ROS 2 is sourced: `source /opt/ros/humble/setup.bash`

---

## Table of Contents

- [Command Structure](#-command-structure)
- [ros2 run](#-ros2-run)
- [ros2 node](#-ros2-node)
- [ros2 topic](#-ros2-topic)
- [ros2 service](#-ros2-service)
- [ros2 action](#-ros2-action)
- [ros2 pkg](#-ros2-pkg)
- [ros2 interface](#-ros2-interface)
- [ros2 param](#-ros2-param)
- [ros2 launch](#-ros2-launch)
- [ros2 bag](#-ros2-bag)
- [ros2 doctor](#-ros2-doctor)
- [Cheat Sheet](#-cheat-sheet)

---

## 🏗️ Command Structure

All ROS 2 commands follow this pattern:

```
ros2 <command> <subcommand> [options] [arguments]
  │      │          │
  │      │          └── Specific flags and values
  │      └── What to do (list, info, echo, etc.)
  └── What to act on (node, topic, service, etc.)
```

Get help for any command:
```bash
ros2 --help           # List all command groups
ros2 topic --help     # List all topic subcommands
ros2 topic echo --help # Help for a specific subcommand
```

---

## ▶️ ros2 run

Run a node from a package.

### Syntax
```bash
ros2 run <package_name> <executable_name> [arguments]
```

### Examples

```bash
# Run the turtlesim simulator
ros2 run turtlesim turtlesim_node

# Run the teleoperation controller
ros2 run turtlesim turtle_teleop_key

# Run a C++ demo publisher
ros2 run demo_nodes_cpp talker

# Run a Python demo subscriber
ros2 run demo_nodes_py listener

# Run with custom node name (remapping)
ros2 run turtlesim turtlesim_node --ros-args --remap __node:=my_turtle

# Run with custom namespace
ros2 run turtlesim turtlesim_node --ros-args --remap __ns:=/robot1

# Run with a parameter override
ros2 run my_pkg my_node --ros-args -p my_param:=42
```

### Notes
- The executable must be listed in `setup.py` (Python) or `CMakeLists.txt` (C++)
- Always source the workspace before running custom nodes
- Use `--ros-args` to pass ROS-specific arguments

---

## 🔵 ros2 node

Inspect running ROS 2 nodes.

### List all running nodes
```bash
ros2 node list
```
**Output:**
```
/turtlesim
/teleop_turtle
/my_node
```

### Get detailed node information
```bash
ros2 node info <node_name>
```
```bash
ros2 node info /turtlesim
```
**Output:**
```
/turtlesim
  Subscribers:
    /turtle1/cmd_vel: geometry_msgs/msg/Twist
  Publishers:
    /parameter_events: rcl_interfaces/msg/ParameterEvent
    /rosout: rcl_interfaces/msg/Log
    /turtle1/color_sensor: turtlesim/msg/Color
    /turtle1/pose: turtlesim/msg/Pose
  Service Servers:
    /clear: std_srvs/srv/Empty
    /kill: turtlesim/srv/Kill
    /reset: std_srvs/srv/Empty
    /spawn: turtlesim/srv/Spawn
    /turtle1/set_pen: turtlesim/srv/SetPen
    /turtle1/teleport_absolute: turtlesim/srv/TeleportAbsolute
    /turtle1/teleport_relative: turtlesim/srv/TeleportRelative
```

---

## 📡 ros2 topic

Inspect, publish, and subscribe to ROS 2 topics.

### List all active topics
```bash
ros2 topic list
```

### List topics with their message types
```bash
ros2 topic list -t
# or
ros2 topic list --show-types
```
**Output:**
```
/parameter_events [rcl_interfaces/msg/ParameterEvent]
/rosout [rcl_interfaces/msg/Log]
/turtle1/cmd_vel [geometry_msgs/msg/Twist]
/turtle1/color_sensor [turtlesim/msg/Color]
/turtle1/pose [turtlesim/msg/Pose]
```

### Show detailed topic information
```bash
ros2 topic info /turtle1/cmd_vel
```
**Output:**
```
Type: geometry_msgs/msg/Twist
Publisher count: 1
Subscription count: 1
```

### Verbose topic info (shows node names)
```bash
ros2 topic info /turtle1/cmd_vel --verbose
```

### Print (echo) messages on a topic
```bash
# Print all messages
ros2 topic echo /turtle1/pose

# Print only 5 messages then stop
ros2 topic echo /turtle1/pose --max-count 5

# Print only specific fields
ros2 topic echo /turtle1/pose --field x --field y
```

### Publish a message from CLI
```bash
# One-shot (send once)
ros2 topic pub --once /chatter std_msgs/msg/String "data: 'Hello World'"

# Publish at 1 Hz continuously
ros2 topic pub --rate 1 /turtle1/cmd_vel geometry_msgs/msg/Twist \
  "{linear: {x: 2.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 1.8}}"

# Publish 10 times at 5 Hz
ros2 topic pub --times 10 --rate 5 /chatter std_msgs/msg/String "data: 'Hi'"
```

### Measure publication frequency
```bash
ros2 topic hz /turtle1/pose
```
**Output:**
```
average rate: 62.499
	min: 0.015s max: 0.017s std dev: 0.00040s window: 64
```

### Measure bandwidth
```bash
ros2 topic bw /turtle1/pose
```
**Output:**
```
Subscribed to [/turtle1/pose]
1.73 KB/s from 62 messages
	Message size mean: 28.00 B min: 28.00 B max: 28.00 B
```

### Measure latency (delay)
```bash
ros2 topic delay /topic_with_header
```
> ⚠️ This only works for messages that include a `std_msgs/msg/Header` with timestamp.

---

## 🔧 ros2 service

Call and inspect ROS 2 services.

### List all available services
```bash
ros2 service list
```
**Output (with turtlesim):**
```
/clear
/kill
/reset
/spawn
/turtle1/set_pen
/turtle1/teleport_absolute
/turtle1/teleport_relative
/turtlesim/describe_parameters
/turtlesim/get_parameter_types
...
```

### Show service type
```bash
ros2 service type /clear
```
**Output:**
```
std_srvs/srv/Empty
```

### Find services by type
```bash
ros2 service find std_srvs/srv/Empty
```
**Output:**
```
/clear
/reset
```

### Call a service
```bash
# Empty service (no request data needed)
ros2 service call /clear std_srvs/srv/Empty {}
ros2 service call /reset std_srvs/srv/Empty {}

# Service with request data
ros2 service call /spawn turtlesim/srv/Spawn \
  "{x: 2.0, y: 2.0, theta: 0.5, name: 'turtle2'}"

# Set pen color
ros2 service call /turtle1/set_pen turtlesim/srv/SetPen \
  "{r: 255, g: 0, b: 128, width: 3, off: 0}"

# Teleport turtle
ros2 service call /turtle1/teleport_absolute turtlesim/srv/TeleportAbsolute \
  "{x: 5.0, y: 5.0, theta: 1.57}"
```

---

## 🎯 ros2 action

Inspect and send goals to ROS 2 actions.

### List all available actions
```bash
ros2 action list
```

### Show action type
```bash
ros2 action info /turtle1/rotate_absolute
```

### Show action interface
```bash
ros2 interface show turtlesim/action/RotateAbsolute
```
**Output:**
```
# The desired heading in radians
float32 theta
---
# The angular displacement in radians to the starting position
float32 delta
---
# The remaining rotation in radians
float32 remaining
```

### Send an action goal
```bash
ros2 action send_goal /turtle1/rotate_absolute turtlesim/action/RotateAbsolute \
  "{theta: 1.5708}"
```
**Output:**
```
Waiting for an action server to become available...
Sending goal:
     theta: 1.5707963267948966

Goal accepted with ID: ...
Result:
    delta: 1.5645...
Goal finished with status: SUCCEEDED
```

---

## 📦 ros2 pkg

Manage and inspect ROS 2 packages.

### List all installed packages
```bash
ros2 pkg list
```

### Search for a specific package
```bash
ros2 pkg list | grep turtlesim
```
**Output:**
```
turtlesim
```

### Show package information
```bash
ros2 pkg xml turtlesim
```
**Output:** Shows the full `package.xml` content.

### Find the location of a package
```bash
ros2 pkg prefix turtlesim
```
**Output:**
```
/opt/ros/humble
```

### List executables in a package
```bash
ros2 pkg executables turtlesim
```
**Output:**
```
turtlesim draw_square
turtlesim mimic
turtlesim turtlesim_node
turtlesim turtle_teleop_key
```

### Create a new package
```bash
# Python package
ros2 pkg create --build-type ament_python <package_name> --dependencies rclpy std_msgs

# C++ package
ros2 pkg create --build-type ament_cmake <package_name> --dependencies rclcpp std_msgs
```

---

## 🔍 ros2 interface

Inspect ROS 2 message, service, and action types.

### List all interfaces
```bash
ros2 interface list
# Filter by type:
ros2 interface list | grep std_msgs
```

### Show message structure
```bash
ros2 interface show std_msgs/msg/String
ros2 interface show geometry_msgs/msg/Twist
ros2 interface show sensor_msgs/msg/Image
```

### Show service structure
```bash
ros2 interface show std_srvs/srv/SetBool
```
**Output:**
```
bool data # e.g. for hardware enabling / disabling
---
bool success   # indicate successful run of triggered service
string message # informational, e.g. for error messages
```

### Show action structure
```bash
ros2 interface show turtlesim/action/RotateAbsolute
```

### Show packages with interfaces
```bash
ros2 interface packages
```

---

## ⚙️ ros2 param

Inspect and set node parameters at runtime.

### List all parameters for a node
```bash
ros2 param list /turtlesim
```
**Output:**
```
/turtlesim:
  background_b
  background_g
  background_r
  qos_overrides./parameter_events.publisher.depth
  ...
```

### Get a parameter value
```bash
ros2 param get /turtlesim background_r
```
**Output:**
```
Integer value is: 69
```

### Set a parameter value
```bash
# Change turtlesim background color
ros2 param set /turtlesim background_r 255
ros2 param set /turtlesim background_g 0
ros2 param set /turtlesim background_b 0
```
> After changing colors, call `/clear` service: `ros2 service call /clear std_srvs/srv/Empty {}`

### Dump all parameters to a YAML file
```bash
ros2 param dump /turtlesim --output-dir /tmp/
```

### Load parameters from YAML file
```bash
ros2 param load /turtlesim /tmp/turtlesim.yaml
```

---

## 🚀 ros2 launch

Run multiple nodes at once using launch files.

### Run a launch file
```bash
ros2 launch <package_name> <launch_file.py>
```

### Examples
```bash
# Launch turtlesim with teleop in one command
ros2 launch turtlesim multisim.launch.py

# Launch your custom launch file
ros2 launch my_beginner_pkg talker_listener.launch.py
```

### Sample launch file
```python
# talker_listener.launch.py
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='demo_nodes_cpp',
            executable='talker',
            name='talker'
        ),
        Node(
            package='demo_nodes_py',
            executable='listener',
            name='listener'
        ),
    ])
```

Run it:
```bash
ros2 launch my_beginner_pkg talker_listener.launch.py
```

---

## 📼 ros2 bag

Record and playback ROS 2 topic data.

### Record all topics
```bash
ros2 bag record -a
```

### Record specific topics
```bash
ros2 bag record /turtle1/pose /turtle1/cmd_vel
```

### Record with custom output name
```bash
ros2 bag record -o my_turtle_session /turtle1/pose
```

### Play back recorded data
```bash
ros2 bag play my_turtle_session
```

### Play back in slow motion (half speed)
```bash
ros2 bag play my_turtle_session --rate 0.5
```

### Inspect a bag file
```bash
ros2 bag info my_turtle_session
```
**Output:**
```
Files:             my_turtle_session_0.db3
Bag size:          268.4 KiB
Storage id:        sqlite3
Duration:          15.108s
Start:             Jun 13 2026 06:00:00.000 (1234567890.000)
End:               Jun 13 2026 06:00:15.108 (1234567905.108)
Messages:          937
Topic information: Topic: /turtle1/pose | Type: turtlesim/msg/Pose | Count: 937
```

---

## 🩺 ros2 doctor

Diagnose your ROS 2 setup for problems.

```bash
# Run full diagnostic check
ros2 doctor

# Run with verbose output
ros2 doctor --report
```

**Output when healthy:**
```
/home/user has passed all 5 checks
```

**Output when there are issues:**
```
   1/5 checks okay
ERROR: EnvironmentCheck: ROS_DOMAIN_ID is set to 42.
WARNING: NetworkCheck: ...
```

---

## 📋 Cheat Sheet

| Goal | Command |
|------|---------|
| Run a node | `ros2 run <pkg> <exe>` |
| List running nodes | `ros2 node list` |
| Node details | `ros2 node info /<node>` |
| List topics | `ros2 topic list` |
| List topics+types | `ros2 topic list -t` |
| Topic details | `ros2 topic info /<topic>` |
| Print topic messages | `ros2 topic echo /<topic>` |
| Topic frequency | `ros2 topic hz /<topic>` |
| Publish once | `ros2 topic pub --once /<topic> <type> "<data>"` |
| List services | `ros2 service list` |
| Call a service | `ros2 service call /<srv> <type> "<args>"` |
| List packages | `ros2 pkg list` |
| Package executables | `ros2 pkg executables <pkg>` |
| Create package | `ros2 pkg create --build-type ament_python <pkg>` |
| Show message type | `ros2 interface show <type>` |
| Get parameter | `ros2 param get /<node> <param>` |
| Set parameter | `ros2 param set /<node> <param> <value>` |
| Record topics | `ros2 bag record -a` |
| Play bag | `ros2 bag play <bag_dir>` |
| Run launch file | `ros2 launch <pkg> <file>.launch.py` |
| Diagnose setup | `ros2 doctor` |
| Get help | `ros2 <cmd> --help` |

---

## ⏭️ Next Steps

Encounter an error? Check:

👉 **[09 — Troubleshooting](09_troubleshooting.md)**

---

*[← Back to README](../README.md)*
