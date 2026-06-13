# 🔍 09 — Troubleshooting Guide

> A comprehensive guide to fixing the most common ROS 2 Humble errors.  
> Symptoms, causes, and step-by-step fixes.

---

## Table of Contents

- [Installation Issues](#-installation-issues)
- [Environment & Sourcing Issues](#-environment--sourcing-issues)
- [Build Issues (colcon)](#-build-issues-colcon)
- [Runtime Issues](#-runtime-issues)
- [Topic Communication Issues](#-topic-communication-issues)
- [Turtlesim Issues](#-turtlesim-issues)
- [Python-Specific Issues](#-python-specific-issues)
- [Network & Multi-Machine Issues](#-network--multi-machine-issues)
- [Diagnostic Commands](#-diagnostic-commands)

---

## 🔧 Installation Issues

### ❌ `Unable to locate package ros-humble-desktop`

**Symptom:**
```
E: Unable to locate package ros-humble-desktop
```

**Causes & Fixes:**

1. **ROS 2 APT repository not added correctly:**
```bash
# Check if the repo file exists
cat /etc/apt/sources.list.d/ros2.list

# If missing or incorrect, re-add it:
sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key \
  -o /usr/share/keyrings/ros-archive-keyring.gpg

echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] \
  http://packages.ros.org/ros2/ubuntu jammy main" \
  | sudo tee /etc/apt/sources.list.d/ros2.list > /dev/null

sudo apt update
sudo apt install ros-humble-desktop -y
```

2. **Wrong Ubuntu version:**
```bash
lsb_release -a  # Must show Ubuntu 22.04 (jammy)
```

---

### ❌ GPG Error During `apt update`

**Symptom:**
```
W: GPG error: http://packages.ros.org/ros2/ubuntu jammy InRelease: The following signatures couldn't be verified...
```

**Fix:**
```bash
sudo rm /usr/share/keyrings/ros-archive-keyring.gpg
sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key \
  -o /usr/share/keyrings/ros-archive-keyring.gpg
sudo apt update
```

---

### ❌ Locale Errors During Installation

**Symptom:**
```
locale: Cannot set LC_ALL to default locale: No such file or directory
```

**Fix:**
```bash
sudo locale-gen en_US en_US.UTF-8
sudo update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
export LANG=en_US.UTF-8
sudo dpkg-reconfigure locales
```

---

## 🌐 Environment & Sourcing Issues

### ❌ `ros2: command not found`

**Symptom:**
```bash
$ ros2
bash: ros2: command not found
```

**Fix:**
```bash
# Source for this session only
source /opt/ros/humble/setup.bash

# OR make permanent (recommended)
echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc
source ~/.bashrc

# Verify
echo $ROS_DISTRO  # Should print: humble
```

---

### ❌ Package Not Found After Building

**Symptom:**
```
Package 'my_beginner_pkg' not found
```

**Fix:**
```bash
# You MUST source the workspace after building
cd ~/ros2_ws
colcon build --packages-select my_beginner_pkg
source install/setup.bash   # ← This is the fix!

# Verify package is found
ros2 pkg list | grep my_beginner_pkg
```

> ⚠️ **Important:** You need to source the workspace in **every new terminal**. Or add it to `.bashrc`.

---

### ❌ Wrong ROS Distribution Sourced

**Symptom:** Commands from ROS Foxy/Galactic interfering, or unexpected behavior.

**Check:**
```bash
echo $ROS_DISTRO    # Should be "humble"
printenv | grep ROS
```

**Fix:**
```bash
# Remove any other ROS sources from ~/.bashrc
gedit ~/.bashrc
# Find and remove lines like:
# source /opt/ros/foxy/setup.bash  ← remove this

# Keep only:
# source /opt/ros/humble/setup.bash
source ~/.bashrc
```

---

## 🔨 Build Issues (colcon)

### ❌ `No module named 'rclpy'`

**Symptom:**
```
ModuleNotFoundError: No module named 'rclpy'
```

**Fix:**
```bash
# Ensure ROS 2 is sourced
source /opt/ros/humble/setup.bash

# Check rclpy is installed
python3 -c "import rclpy; print('rclpy OK')"
```

---

### ❌ `SetuptoolsDeprecationWarning` During Build

**Symptom:**
```
SetuptoolsDeprecationWarning: setup.py install is deprecated.
```

**Fix:** This is usually a warning, not an error. To suppress it:
```bash
pip3 install --upgrade setuptools
```

Or add to `setup.cfg`:
```ini
[build_sphinx]
warning-is-error = 0
```

---

### ❌ Build Fails with `stderr` Errors

**Symptom:**
```
Starting >>> my_pkg
--- stderr: my_pkg
  ERROR: ...
```

**Common causes:**

1. **Syntax error in Python file:**
```bash
python3 -c "import my_beginner_pkg.my_node"  # Will show syntax errors
```

2. **Missing dependency in `package.xml`:**
```xml
<!-- Add missing dependency -->
<depend>geometry_msgs</depend>
```

3. **Wrong import statement:**
```python
# Wrong:
from std_msgs import String
# Correct:
from std_msgs.msg import String
```

---

### ❌ `colcon: command not found`

**Fix:**
```bash
sudo apt install python3-colcon-common-extensions -y
```

---

## ⚡ Runtime Issues

### ❌ `No executable found`

**Symptom:**
```
No executable found
```

**Fix checklist:**

1. Check that the entry point is in `setup.py`:
```python
entry_points={
    'console_scripts': [
        'my_node = my_beginner_pkg.my_node:main',  # ← must be here
    ],
},
```

2. Rebuild and re-source:
```bash
cd ~/ros2_ws
colcon build --packages-select my_beginner_pkg
source install/setup.bash
```

3. List available executables:
```bash
ros2 pkg executables my_beginner_pkg
```

---

### ❌ Node Crashes Immediately

**Symptom:** Node starts but immediately exits.

**Fix:**

1. Check the error message carefully
2. Add a try-except in your `main()`:
```python
def main(args=None):
    rclpy.init(args=args)
    try:
        node = MyNode()
        rclpy.spin(node)
    except Exception as e:
        print(f'Node crashed: {e}')
        import traceback
        traceback.print_exc()
    finally:
        rclpy.shutdown()
```

3. Run with more verbose logging:
```bash
ros2 run my_pkg my_node --ros-args --log-level DEBUG
```

---

### ❌ `[WARN] [rcl]: RCL_DOMAIN_ID`

**Symptom:**
```
[WARN] [rcl]: RCL_DOMAIN_ID is not set. Using default domain ID 0.
```

This is just a warning, not an error. To silence it:
```bash
export ROS_DOMAIN_ID=0
echo "export ROS_DOMAIN_ID=0" >> ~/.bashrc
```

---

## 📡 Topic Communication Issues

### ❌ Subscriber Not Receiving Messages

**Checklist:**

```bash
# 1. Is the publisher running?
ros2 node list

# 2. Is the topic being published?
ros2 topic list | grep <your_topic>

# 3. Are topic names exactly matching? (case-sensitive!)
ros2 topic info /chatter

# 4. Are the message types matching?
ros2 topic info /chatter --verbose

# 5. Echo the topic to see if data is flowing
ros2 topic echo /chatter
```

**Common cause — topic name mismatch:**
```python
# Publisher (creates topic):
self.publisher_ = self.create_publisher(String, 'chatter', 10)
# This creates: /chatter

# Subscriber (must match EXACTLY):
self.subscription = self.create_subscription(String, 'chatter', ...)
# This subscribes to: /chatter  ✅

# Wrong:
self.subscription = self.create_subscription(String, 'Chatter', ...)
# This subscribes to: /Chatter  ❌ (different capitalization!)
```

---

### ❌ High Message Latency / Queue Drops

**Symptom:** Subscriber receives messages but with significant delay.

**Fix:** Reduce QoS depth or switch to `BEST_EFFORT`:
```python
from rclpy.qos import QoSProfile, ReliabilityPolicy, HistoryPolicy

qos = QoSProfile(
    reliability=ReliabilityPolicy.BEST_EFFORT,
    history=HistoryPolicy.KEEP_LAST,
    depth=1  # Only keep most recent message
)

self.subscription = self.create_subscription(
    MyMsg, 'topic', self.callback, qos)
```

---

## 🐢 Turtlesim Issues

### ❌ Turtlesim Window Doesn't Open

**Fix:**
```bash
# On Ubuntu 22.04 with Wayland, try:
export QT_QPA_PLATFORM=xcb
ros2 run turtlesim turtlesim_node
```

**Or use X11:**
```bash
# If using SSH with X forwarding:
ssh -X user@robot
DISPLAY=:0 ros2 run turtlesim turtlesim_node
```

---

### ❌ Turtle Not Moving (teleop not working)

**Cause:** The teleop terminal doesn't have keyboard focus.

**Fix:** Click on the terminal running `turtle_teleop_key` to give it focus. Teleop only reads keys when that terminal is in focus.

---

### ❌ `turtlesim: command not found`

**Fix:**
```bash
sudo apt install ros-humble-turtlesim -y
source /opt/ros/humble/setup.bash
```

---

## 🐍 Python-Specific Issues

### ❌ `ImportError: cannot import name 'String' from 'std_msgs'`

**Fix:**
```python
# Wrong:
from std_msgs import String

# Correct:
from std_msgs.msg import String
```

### ❌ `AttributeError: 'NoneType' has no attribute 'spin'`

**Cause:** Calling `rclpy.spin()` before `rclpy.init()`.

**Fix:** Always initialize first:
```python
def main(args=None):
    rclpy.init(args=args)  # MUST be first!
    node = MyNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
```

---

### ❌ Timer callback not being called

**Cause:** The node is not being spun.

**Fix:** Ensure `rclpy.spin()` or `rclpy.spin_once()` is called:
```python
rclpy.spin(node)  # Blocks and processes all callbacks
# OR
while rclpy.ok():
    rclpy.spin_once(node, timeout_sec=0.1)
```

---

## 🌐 Network & Multi-Machine Issues

### Nodes on different machines can't communicate

**Fix:**
```bash
# Set the SAME domain ID on all machines
export ROS_DOMAIN_ID=42
echo "export ROS_DOMAIN_ID=42" >> ~/.bashrc

# Ensure machines are on the same subnet
ping <other_machine_ip>

# Disable firewall (testing only!)
sudo ufw disable
```

---

## 🩺 Diagnostic Commands

Run these when something isn't working:

```bash
# 1. Check ROS environment
printenv | grep ROS
echo $ROS_DISTRO  # Should be: humble

# 2. Check if nodes are running
ros2 node list

# 3. Check if topics are active
ros2 topic list

# 4. Full system diagnosis
ros2 doctor

# 5. Verbose ROS 2 doctor report
ros2 doctor --report

# 6. Check package installation
ros2 pkg list | grep <package_name>

# 7. Test basic ROS 2 communication (open 2 terminals)
# Terminal 1:
ros2 run demo_nodes_cpp talker
# Terminal 2:
ros2 run demo_nodes_py listener
# If you see messages in Terminal 2, ROS 2 is working!

# 8. Check Python import
python3 -c "import rclpy; print('rclpy version:', rclpy.__version__)"

# 9. Check colcon build output
cd ~/ros2_ws && colcon build 2>&1 | grep -E "ERROR|WARN|Finished"
```

---

## 💡 General Tips

1. **Always open a fresh terminal** when something seems broken — old environment variables can cause confusion.
2. **Source order matters:** source base ROS 2 FIRST, then your workspace.
3. **`ros2 doctor`** is your best friend for diagnosing setup issues.
4. **Check the ROS 2 Answers forum:** [answers.ros.org](https://answers.ros.org) has solutions for almost every error.
5. **Read error messages carefully** — they usually tell you exactly what's wrong.
6. **Use `--log-level DEBUG`** to get maximum information from a misbehaving node.

---

*[← Back to README](../README.md)*
