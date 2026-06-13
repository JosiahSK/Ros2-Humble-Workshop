# 🕸️ 07 — rqt_graph: Visualizing Node Communication

> **Prerequisite:** At least one node running (turtlesim recommended)  
> **Tool:** `rqt_graph` — a GUI tool that draws the ROS 2 communication graph

---

## Table of Contents

- [What is rqt_graph?](#-what-is-rqt_graph)
- [Installing rqt_graph](#-installing-rqt_graph)
- [Launching rqt_graph](#-launching-rqt_graph)
- [Understanding the Graph](#-understanding-the-graph)
- [Graph with Turtlesim](#-graph-with-turtlesim)
- [Graph with Publisher and Subscriber](#-graph-with-publisher-and-subscriber)
- [rqt_graph Controls](#-rqt_graph-controls)
- [Other rqt Tools](#-other-rqt-tools)
- [CLI Alternatives](#-cli-alternatives)

---

## 🤔 What is rqt_graph?

**rqt_graph** is a GUI plugin for the **rqt** framework that renders a **live graph** showing:

- 🔵 **Ellipses/Ovals** = Running ROS 2 Nodes
- ➡️ **Arrows** = Topic connections (who publishes to whom)
- 📌 **Arrow labels** = Topic names

It's like an X-ray of your ROS 2 system — invaluable for:
- **Debugging** connection issues ("Why isn't my subscriber receiving data?")
- **Understanding** how nodes relate to each other
- **Documenting** your system architecture
- **Teaching** and presenting ROS 2 systems

---

## 🔧 Installing rqt_graph

```bash
sudo apt install ros-humble-rqt-graph -y

# Or install all rqt plugins at once (recommended):
sudo apt install ~nros-humble-rqt* -y
```

---

## 🚀 Launching rqt_graph

```bash
rqt_graph
```

Or launch it through the `rqt` GUI:
```bash
rqt
# Then: Plugins → Introspection → Node Graph
```

---

## 🗺️ Understanding the Graph

![rqt_graph Demo](images/rqt_graph_demo.png)

### Graph Elements

| Element | Shape | Color | Meaning |
|---------|-------|-------|---------|
| Node | Oval/Ellipse | Blue/Green | A running ROS 2 node |
| Topic | Rectangle (optional) | Grey | A topic being published |
| Arrow | Directed line | Black | Data flow direction |
| Self-arrow | Loop | Grey | Node subscribes to its own topic |

### Reading the Graph

```
/teleop_turtle ─────/turtle1/cmd_vel────▶ /turtlesim
     ↑                                          │
  (Publisher)                               (Subscriber)
  publishes here                           receives here
```

This means:
- `/teleop_turtle` is **publishing** velocity commands
- `/turtlesim` is **subscribing** to those commands
- The arrow goes FROM publisher TO subscriber

---

## 🐢 Graph with Turtlesim

Let's see a real example. Open **4 terminals**:

### Terminal 1 — Start turtlesim
```bash
ros2 run turtlesim turtlesim_node
```

### Terminal 2 — Start teleop
```bash
ros2 run turtlesim turtle_teleop_key
```

### Terminal 3 — Open rqt_graph
```bash
rqt_graph
```

### What you should see:
```
/teleop_turtle ──── /turtle1/cmd_vel ────▶ /turtlesim
```

### Refresh the graph:
Click the **🔄 Refresh** button (circular arrow icon) in rqt_graph if the graph appears empty.

---

## 📡 Graph with Publisher and Subscriber

Run your custom nodes:

### Terminal 1 — Publisher
```bash
ros2 run my_beginner_pkg simple_publisher
```

### Terminal 2 — Subscriber
```bash
ros2 run my_beginner_pkg simple_subscriber
```

### Terminal 3 — rqt_graph
```bash
rqt_graph
```

**Expected graph:**
```
/simple_publisher ──── /chatter ────▶ /simple_subscriber
```

### Add more subscribers to see many-to-many:
```bash
# Terminal 4
ros2 run my_beginner_pkg simple_subscriber --ros-args --remap __node:=subscriber_2
```

**New graph:**
```
                              ┌────▶ /simple_subscriber
/simple_publisher ─/chatter──┤
                              └────▶ /subscriber_2
```

---

## 🎛️ rqt_graph Controls

### Display Options (top toolbar)

| Control | Description |
|---------|-------------|
| **Nodes only** | Show only nodes, hide topic labels |
| **Nodes/Topics (all)** | Show nodes AND all topics |
| **Nodes/Topics (active)** | Show nodes and topics with active connections |
| **🔄 Refresh** | Re-scan the ROS 2 graph |
| **Hide:** | Checkboxes to hide `Dead sinks`, `Leaf topics`, `Debug` |

### Filtering

- **Hide dead sinks:** Hides nodes with no subscribers (good for reducing clutter)
- **Hide leaf topics:** Hides topics with no connection on one end
- **Hide debug:** Hides `/rosout` and `/parameter_events` (noisy system topics)

> 💡 **Tip:** Check "Hide debug" to get a cleaner view of your actual application nodes.

### Navigation

| Action | How |
|--------|-----|
| **Zoom in/out** | Scroll wheel |
| **Pan** | Click and drag on background |
| **Center graph** | Double-click on background |
| **Select node** | Single click |

---

## 🔧 Other rqt Tools

`rqt_graph` is just one plugin. The full `rqt` suite includes:

### rqt_console — Log message viewer
```bash
ros2 run rqt_console rqt_console
```
Shows all ROS 2 log messages (INFO, WARN, ERROR) in a filterable table.

### rqt_plot — Real-time data plotter
```bash
ros2 run rqt_plot rqt_plot
```
Plots numeric topic data over time (e.g., turtle's x position vs time).

**Example — plot turtle's x position:**
```
Topic: /turtle1/pose
Field: x
```

### rqt_topic — Topic inspector
```bash
ros2 run rqt_topic rqt_topic
```
GUI version of `ros2 topic list` and `ros2 topic echo`.

### rqt_service_caller — Service caller GUI
```bash
ros2 run rqt_service_caller rqt_service_caller
```
Call any ROS 2 service through a GUI (no CLI needed).

---

## ⌨️ CLI Alternatives

If you can't use a GUI (e.g., SSH into a robot), use these CLI commands:

### View node graph as text
```bash
# List all nodes
ros2 node list

# Detailed info for a specific node (shows publishers/subscribers)
ros2 node info /turtlesim
```

**Output of `ros2 node info /turtlesim`:**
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
    ...
```

### Check who publishes/subscribes to a topic
```bash
ros2 topic info /turtle1/cmd_vel --verbose
```

**Output:**
```
Type: geometry_msgs/msg/Twist

Publisher count: 1
Node name: teleop_turtle
Node namespace: /
Topic: /turtle1/cmd_vel
...

Subscription count: 1
Node name: turtlesim
Node namespace: /
Topic: /turtle1/cmd_vel
...
```

---

## 💡 Practical Tips

1. **Always refresh** — rqt_graph doesn't auto-update. Click refresh after starting nodes.
2. **Start nodes before rqt_graph** — The graph can only show what's currently running.
3. **Use "Nodes/Topics (active)"** — The cleanest view for debugging.
4. **Check topic names carefully** — A typo in `/turtle1/cmd_vel` means no connection in the graph.
5. **Export as image** — File → Export for documentation purposes.

---

## ⏭️ Next Steps

Master the CLI tools for ROS 2:

👉 **[08 — CLI Commands](08_cli_commands.md)**

---

*[← Back to README](../README.md)*
