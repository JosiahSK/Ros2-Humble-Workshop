# 🐢 06 — Running and Understanding Turtlesim

> **Prerequisite:** ROS 2 Humble installed and sourced  
> **Package:** `turtlesim` — a simple 2D simulator for learning ROS 2 concepts

---

## Table of Contents

- [What is Turtlesim?](#-what-is-turtlesim)
- [Installing Turtlesim](#-installing-turtlesim)
- [Launching Turtlesim](#-launching-turtlesim)
- [Controlling the Turtle](#-controlling-the-turtle)
- [Turtlesim Topics](#-turtlesim-topics)
- [Turtlesim Services](#-turtlesim-services)
- [Controlling from CLI](#-controlling-from-cli)
- [Spawning Multiple Turtles](#-spawning-multiple-turtles)
- [Python Turtle Controller](#-python-turtle-controller)
- [Drawing Shapes](#-drawing-shapes)
- [Turtlesim Architecture](#-turtlesim-architecture)

---

## 🤔 What is Turtlesim?

**Turtlesim** is a simple 2D turtle simulator that ships with ROS 2. It's the classic "Hello World" of ROS 2 learning.

![Turtlesim Demo](images/turtlesim_demo.png)

### Why Turtlesim?
- ✅ Pre-installed with ROS 2 Desktop
- ✅ Perfect for learning topics, services, and actions
- ✅ Visual feedback makes learning intuitive
- ✅ No real robot hardware needed
- ✅ Classic ROS teaching tool (inspired by Logo turtle graphics)

### What the Turtle Does
- Lives in a **10×10 unit** 2D world
- Can move **forward/backward** (linear velocity)
- Can **rotate** (angular velocity)
- Draws a **trail** as it moves
- Starts at position **(5.54, 5.54)** facing **0 radians**

---

## 🔧 Installing Turtlesim

```bash
sudo apt install ros-humble-turtlesim -y
```

Verify installation:
```bash
ros2 pkg list | grep turtlesim
```
**Output:**
```
turtlesim
```

---

## 🚀 Launching Turtlesim

You need at least **two terminals** for the basic demo.

### Terminal 1 — Start the turtlesim simulator
```bash
ros2 run turtlesim turtlesim_node
```

**What happens:**
- A blue window opens showing the turtle
- The terminal shows:
```
[INFO] [turtlesim]: Starting turtlesim with node name /turtlesim
[INFO] [turtlesim]: Spawning turtle [turtle1] at x=[5.544445], y=[5.544445], theta=[0.000000]
```

> 💡 The `/turtlesim` node is now running and waiting for commands!

### Terminal 2 — Start keyboard teleop
```bash
ros2 run turtlesim turtle_teleop_key
```

**What happens:**
```
Reading from keyboard
---------------------------
Use arrow keys to move the turtle.
Use G|B|V|C|D|E|R|T keys to rotate to absolute orientations. 'F' to cancel a rotation.
'Q' to quit.
```

Now use your **arrow keys** to drive the turtle! 🎮

---

## 📡 Turtlesim Topics

Turtlesim exposes several interesting topics:

```bash
ros2 topic list
```
**Output:**
```
/parameter_events
/rosout
/turtle1/cmd_vel
/turtle1/color_sensor
/turtle1/pose
```

### Topic Details

#### `/turtle1/cmd_vel` — Velocity Commands (INPUT)
- **Type:** `geometry_msgs/msg/Twist`
- **Direction:** You publish here → Turtle responds
- **Fields:**
  ```
  linear.x   → Forward speed (positive = forward, negative = backward)
  angular.z  → Rotation speed (positive = counter-clockwise, negative = clockwise)
  ```

#### `/turtle1/pose` — Turtle Position (OUTPUT)
- **Type:** `turtlesim/msg/Pose`
- **Direction:** Turtlesim publishes here → You subscribe
- **Fields:**
  ```
  x                  → X position (0 to ~11)
  y                  → Y position (0 to ~11)
  theta              → Orientation in radians (-π to π)
  linear_velocity    → Current linear speed
  angular_velocity   → Current angular speed
  ```

#### `/turtle1/color_sensor` — Background Color (OUTPUT)
- **Type:** `turtlesim/msg/Color`
- **Fields:** `r, g, b` — RGB color under the turtle

### Monitor the turtle's position in real time:
```bash
ros2 topic echo /turtle1/pose
```
**Sample output:**
```yaml
x: 5.544444561004639
y: 5.544444561004639
theta: 0.0
linear_velocity: 0.0
angular_velocity: 0.0
---
x: 6.123456
y: 5.987654
theta: 0.523599
linear_velocity: 2.0
angular_velocity: 1.0
---
```

---

## 🔧 Turtlesim Services

Turtlesim also provides **services** (request-response interaction):

```bash
ros2 service list
```
**Output:**
```
/clear
/kill
/reset
/spawn
/turtle1/set_pen
/turtle1/teleport_absolute
/turtle1/teleport_relative
```

### Clearing the trail
```bash
ros2 service call /clear std_srvs/srv/Empty {}
```

### Resetting turtlesim (clear + return turtle to center)
```bash
ros2 service call /reset std_srvs/srv/Empty {}
```

### Changing pen color
```bash
ros2 service call /turtle1/set_pen turtlesim/srv/SetPen \
  "{r: 255, g: 0, b: 0, width: 5, 'off': 0}"
```
This makes the trail **red** and **thick**!

### Pen color options:
```bash
# Red pen
"{r: 255, g: 0, b: 0, width: 3, off: 0}"
# Green pen
"{r: 0, g: 255, b: 0, width: 3, off: 0}"
# Blue pen
"{r: 0, g: 0, b: 255, width: 3, off: 0}"
# No trail
"{r: 0, g: 0, b: 0, width: 1, off: 1}"
```

### Teleport turtle to exact position
```bash
ros2 service call /turtle1/teleport_absolute turtlesim/srv/TeleportAbsolute \
  "{x: 5.0, y: 5.0, theta: 0.0}"
```

---

## ⌨️ Controlling from CLI

Without teleop, you can manually publish movement commands:

### Move forward for a moment
```bash
ros2 topic pub --once /turtle1/cmd_vel geometry_msgs/msg/Twist \
  "{linear: {x: 2.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}"
```

### Make the turtle spin in place
```bash
ros2 topic pub --rate 10 /turtle1/cmd_vel geometry_msgs/msg/Twist \
  "{linear: {x: 0.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 2.0}}"
```

### Draw a circle (move + turn simultaneously)
```bash
ros2 topic pub --rate 10 /turtle1/cmd_vel geometry_msgs/msg/Twist \
  "{linear: {x: 1.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 1.0}}"
```

### Stop all movement
```bash
ros2 topic pub --once /turtle1/cmd_vel geometry_msgs/msg/Twist \
  "{linear: {x: 0.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}"
```

---

## 🐠 Spawning Multiple Turtles

You can have multiple turtles in the same simulator!

```bash
ros2 service call /spawn turtlesim/srv/Spawn \
  "{x: 2.0, y: 2.0, theta: 0.0, name: 'turtle2'}"
```

**Expected output:**
```yaml
name: turtle2
```

Now new topics are available:
```
/turtle2/cmd_vel
/turtle2/pose
/turtle2/color_sensor
```

Control turtle2 independently:
```bash
ros2 topic pub --rate 5 /turtle2/cmd_vel geometry_msgs/msg/Twist \
  "{linear: {x: 1.5, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: -1.0}}"
```

Kill a turtle:
```bash
ros2 service call /kill turtlesim/srv/Kill "{name: 'turtle2'}"
```

---

## 🐍 Python Turtle Controller

See [05 — Publishers & Subscribers](05_pub_sub.md) for the full `turtle_controller.py`.

Run it alongside turtlesim:
```bash
# Terminal 1
ros2 run turtlesim turtlesim_node

# Terminal 2
ros2 run my_beginner_pkg turtle_controller
```

---

## 🔷 Drawing Shapes

Use these CLI commands to draw geometric shapes:

### Square (manual approach)
```bash
# Side 1 — move forward
ros2 topic pub --once /turtle1/cmd_vel geometry_msgs/msg/Twist "{linear: {x: 2.0}}"
sleep 2
# Turn 90 degrees
ros2 topic pub --once /turtle1/cmd_vel geometry_msgs/msg/Twist "{angular: {z: 1.5708}}"
sleep 1
# Repeat for each side...
```

> 💡 For automated shape drawing, write a Python script using `rclpy`. See the examples folder!

---

## 🏗️ Turtlesim Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Turtlesim System                        │
│                                                             │
│  ┌────────────────┐   /turtle1/cmd_vel   ┌───────────────┐ │
│  │ turtle_teleop  │ ────────────────────▶ │               │ │
│  │     _key       │                       │  turtlesim    │ │
│  └────────────────┘                       │    _node      │ │
│                                           │               │ │
│  ┌────────────────┐                       │  /turtle1     │ │
│  │  Your Python   │ ────────────────────▶ │  /pose ──────▶│ │
│  │    Node        │   /turtle1/cmd_vel    │               │ │
│  └────────────────┘                       └───────────────┘ │
│                                                             │
│  ┌────────────────┐   /turtle1/pose                        │
│  │  CLI Commands  │ ◀───────────── turtlesim publishes     │
│  │ (ros2 topic   │                                         │
│  │   echo)       │                                         │
│  └────────────────┘                                        │
└─────────────────────────────────────────────────────────────┘
```

---

## ⏭️ Next Steps

Visualize the node-topic graph:

👉 **[07 — rqt_graph](07_rqt_graph.md)**

---

*[← Back to README](../README.md)*
