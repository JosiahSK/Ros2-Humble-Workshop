# 🔧 01 — ROS 2 Humble Installation Guide

> **Target System:** Ubuntu 22.04 LTS (Jammy Jellyfish)  
> **ROS 2 Version:** Humble Hawksbill (LTS — supported until May 2027)  
> **Estimated Time:** 20–30 minutes

---

## Table of Contents

- [Before You Begin](#-before-you-begin)
- [Step 1 — Set Locale](#step-1--set-locale)
- [Step 2 — Enable the Universe Repository](#step-2--enable-the-universe-repository)
- [Step 3 — Add the ROS 2 APT Repository](#step-3--add-the-ros-2-apt-repository)
- [Step 4 — Install ROS 2 Packages](#step-4--install-ros-2-packages)
- [Step 5 — Environment Setup](#step-5--environment-setup)
- [Step 6 — Verify Installation](#step-6--verify-installation)
- [Install Additional Tools](#-install-additional-tools)
- [Installation Variants](#-installation-variants)
- [Expected Output](#-expected-output)
- [Troubleshooting](#-troubleshooting)

---

## 🔍 Before You Begin

Open a terminal and check your Ubuntu version:
```bash
lsb_release -a
```

**Expected output:**
```
No LSB modules are available.
Distributor ID: Ubuntu
Description:    Ubuntu 22.04.x LTS
Release:        22.04
Codename:       jammy
```

> ⚠️ **Important:** ROS 2 Humble requires **exactly Ubuntu 22.04**. It will NOT install correctly on Ubuntu 20.04 or 24.04.

---

## Step 1 — Set Locale

ROS 2 requires a UTF-8 locale. Set it up first:

```bash
locale  # check current locale

sudo apt update && sudo apt install locales -y
sudo locale-gen en_US en_US.UTF-8
sudo update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
export LANG=en_US.UTF-8

locale  # verify settings
```

**Expected output of final `locale` command:**
```
LANG=en_US.UTF-8
LANGUAGE=
LC_CTYPE="en_US.UTF-8"
LC_NUMERIC="en_US.UTF-8"
LC_TIME="en_US.UTF-8"
...
```

---

## Step 2 — Enable the Universe Repository

Ubuntu's Universe repository contains community-maintained packages required by ROS 2:

```bash
sudo apt install software-properties-common -y
sudo add-apt-repository universe
sudo apt update
```

---

## Step 3 — Add the ROS 2 APT Repository

This step adds the official ROS 2 package repository to your system:

```bash
# Install curl if not already installed
sudo apt update && sudo apt install curl -y

# Download and store the ROS 2 GPG key
sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key \
  -o /usr/share/keyrings/ros-archive-keyring.gpg

# Add the ROS 2 repository to your sources list
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] \
  http://packages.ros.org/ros2/ubuntu \
  $(. /etc/os-release && echo $UBUNTU_CODENAME) main" \
  | sudo tee /etc/apt/sources.list.d/ros2.list > /dev/null

# Update package lists
sudo apt update
sudo apt upgrade -y
```

> 💡 **What this does:** It tells your system's `apt` package manager where to find ROS 2 packages. The GPG key ensures the packages are authentic and haven't been tampered with.

---

## Step 4 — Install ROS 2 Packages

You have three installation options. **We recommend Desktop Install** for beginners:

### Option A: Desktop Install (Recommended ✅)
Includes ROS, RViz 2, demos, and tutorials:
```bash
sudo apt install ros-humble-desktop -y
```

### Option B: Desktop-Full Install
Includes everything in Desktop plus additional simulators and perception packages:
```bash
sudo apt install ros-humble-desktop-full -y
```

### Option C: Base Install (Minimal)
ROS 2 core packages only — no GUI tools:
```bash
sudo apt install ros-humble-ros-base -y
```

> ⏳ **This will take 5–15 minutes** depending on your internet speed. The download is approximately 1.5–3 GB.

---

## Step 5 — Environment Setup

After installation, you must **source** ROS 2 in every terminal. To do it automatically:

```bash
# Add source command to your .bashrc so it loads every time you open a terminal
echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc

# Apply changes to the current terminal session
source ~/.bashrc
```

**What is sourcing?**  
Sourcing a script runs it in the current shell, setting up environment variables like `$ROS_DISTRO`, `$AMENT_PREFIX_PATH`, and `$PATH` that ROS 2 tools need to function.

### Verify the environment variable:
```bash
echo $ROS_DISTRO
```
**Expected output:**
```
humble
```

---

## Step 6 — Verify Installation

Run the classic ROS 2 talker-listener demo to confirm everything works:

### Terminal 1 — Start the talker node:
```bash
ros2 run demo_nodes_cpp talker
```

**Expected output in Terminal 1:**
```
[INFO] [1234567890.123456789] [talker]: Publishing: 'Hello World: 1'
[INFO] [1234567890.223456789] [talker]: Publishing: 'Hello World: 2'
[INFO] [1234567890.323456789] [talker]: Publishing: 'Hello World: 3'
...
```

### Terminal 2 — Start the listener node:
```bash
ros2 run demo_nodes_py listener
```

**Expected output in Terminal 2:**
```
[INFO] [1234567890.134567890] [listener]: I heard: [Hello World: 1]
[INFO] [1234567890.234567890] [listener]: I heard: [Hello World: 2]
[INFO] [1234567890.334567890] [listener]: I heard: [Hello World: 3]
...
```

🎉 **If you see these outputs, ROS 2 Humble is successfully installed!**

Press `Ctrl+C` in both terminals to stop the nodes.

---

## 🧰 Install Additional Tools

These tools are not included by default but are very useful:

### colcon (Build Tool)
```bash
sudo apt install python3-colcon-common-extensions -y
```

### rosdep (Dependency Manager)
```bash
sudo apt install python3-rosdep -y
sudo rosdep init
rosdep update
```

### Turtlesim (Learning Simulator)
```bash
sudo apt install ros-humble-turtlesim -y
```

### rqt and rqt_graph (Visualization Tools)
```bash
sudo apt install ~nros-humble-rqt* -y
```

### ros2-control (for advanced robot control)
```bash
sudo apt install ros-humble-ros2-control ros-humble-ros2-controllers -y
```

---

## 📊 Installation Variants

| Variant | Command | Size | Includes |
|---------|---------|------|---------|
| **Desktop** ✅ | `ros-humble-desktop` | ~1.5 GB | ROS core + RViz2 + demos |
| **Desktop-Full** | `ros-humble-desktop-full` | ~3 GB | Desktop + simulators |
| **Base** | `ros-humble-ros-base` | ~500 MB | Core only, no GUI |
| **Dev Tools** | `ros-dev-tools` | ~200 MB | colcon, rosdep, etc. |

---

## ✅ Expected Output

After successful installation, these commands should work:

```bash
# Check ROS 2 version
ros2 --version
# Output: ros2: ROS client library for the rcl C API
#         rcl version: 1.6.0

# List available nodes (none running yet)
ros2 node list
# Output: (empty — no running nodes)

# Check the ROS distribution
echo $ROS_DISTRO
# Output: humble

# List installed packages
ros2 pkg list | head -20
# Output: (list of installed packages)
```

---

## 🔍 Troubleshooting

### Problem: `ros2: command not found`
**Cause:** ROS 2 environment is not sourced.  
**Fix:**
```bash
source /opt/ros/humble/setup.bash
# OR add it permanently:
echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc && source ~/.bashrc
```

### Problem: `Unable to locate package ros-humble-desktop`
**Cause:** The ROS 2 APT repository was not added correctly.  
**Fix:** Repeat Step 3. Verify the file exists:
```bash
cat /etc/apt/sources.list.d/ros2.list
```

### Problem: GPG error during `apt update`
**Fix:**
```bash
sudo rm /usr/share/keyrings/ros-archive-keyring.gpg
# Repeat the curl command from Step 3
```

### Problem: `locale: Cannot set LC_ALL`
**Fix:**
```bash
sudo locale-gen en_US.UTF-8
sudo dpkg-reconfigure locales
```

---

## ⏭️ Next Steps

Now that ROS 2 is installed, proceed to:

👉 **[02 — Workspace Setup](02_workspace_setup.md)**

---

*[← Back to README](../README.md)*
