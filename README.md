# Rover Control - Ignition Fortress Quick Reference

## Quick Start

```bash
# Start Ignition Fortress simulation
./start_simulation.sh

# OR manually:
source install/setup.bash
ros2 launch rover_control gazebo.launch.py
```

## System Requirements

- **Simulator**: Ignition Fortress (not Gazebo Classic)
- **ROS2**: Humble
- **Bridges**: ros_gz_sim, ros_gz_bridge

## Control Methods

### 1. Keyboard Teleop
```bash
source install/setup.bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
```

### 2. Direct ROS2 Commands
```bash
# Move forward
ros2 topic pub /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.5}}" -1

# Turn left
ros2 topic pub /cmd_vel geometry_msgs/msg/Twist "{angular: {z: 0.5}}" -1

# Stop
ros2 topic pub /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.0}}" -1
```

### 3. MCP Commands (via ros2-mcp-server)

```python
# Move forward 2 seconds
mcp_ros2-mcp-server_publish_message(
    topic="/cmd_vel",
    message_type="geometry_msgs/msg/Twist",
    data={"linear": {"x": 0.5}, "angular": {"z": 0.0}},
    duration=2.0
)

# Turn left
mcp_ros2-mcp-server_publish_message(
    topic="/cmd_vel",
    message_type="geometry_msgs/msg/Twist",
    data={"linear": {"x": 0.0}, "angular": {"z": 0.5}},
    duration=2.0
)

# Go to goal position
mcp_ros2-mcp-server_publish_message(
    topic="/goal_pose",
    message_type="geometry_msgs/msg/PoseStamped",
    data={
        "header": {"frame_id": "map"},
        "pose": {"position": {"x": 5.0, "y": 5.0}, "orientation": {"w": 1.0}}
    }
)

# Get camera image
image = mcp_ros2-mcp-server_get_camera_image(
    topic="/camera/image_raw",
    encoding="jpeg"
)
```

## Monitor Rover

```bash
# List all topics
ros2 topic list

# Watch position
ros2 topic echo /odom

# Watch lidar
ros2 topic echo /scan

# Monitor camera
ros2 topic hz /camera/image_raw
```

## Available Topics

After starting simulation:

**Inputs (Command the rover):**
- `/cmd_vel` - Velocity commands (Twist)
- `/goal_pose` - Navigation goals (PoseStamped)

**Outputs (Sensor data):**
- `/odom` - Odometry (position, velocity)
- `/scan` - Lidar scans
- `/camera/image_raw` - Camera images

## Common Tasks

### Drive Forward for 3 Seconds
```bash
ros2 topic pub /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.3}}" -r 10 &
sleep 3
ros2 topic pub /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.0}}" -1
pkill -f "ros2 topic pub"
```

### Navigate to Goal (requires rover_controller node)
```bash
# Start controller
ros2 run rover_control rover_controller.py &

# Send goal
ros2 topic pub /goal_pose geometry_msgs/msg/PoseStamped \
  "{header: {frame_id: 'map'}, pose: {position: {x: 5.0, y: 5.0}}}" -1
```

## File Locations

- **SDF Model**: `src/rover_control/urdf/rover.sdf`
- **World**: `src/rover_control/worlds/rover_world.world`
- **Controller**: `src/rover_control/scripts/rover_controller.py`
- **MCP Bridge**: `src/rover_control/scripts/mcp_bridge.py`
- **Launch**: `src/rover_control/launch/gazebo.launch.py`

## Rebuild Package

```bash
colcon build --packages-select rover_control --symlink-install
source install/setup.bash
```

## Troubleshooting

**Rover won't move?**
- Check Ignition is running: `ign topic -l`
- Verify topic bridges: `ros2 topic list | grep cmd_vel`
- Check messages: `ros2 topic echo /cmd_vel`
- Unpause physics in Ignition GUI (press spacebar)

**No sensor data?**
- Check bridges are running: `ros2 node list`
- Verify topics: `ros2 topic list`
- Check Ignition topic: `ign topic -e -t /scan`

**Bridge errors?**
- Install dependencies: `sudo apt install ros-humble-ros-gz-sim ros-humble-ros-gz-bridge`

**Won't spawn?**
- Check SDF file: `ign sdf -k src/rover_control/urdf/rover.sdf`
- View Ignition logs: `~/.ignition/gazebo/server.log`

## Ignition vs Gazebo Classic

This package uses **Ignition Fortress** (now called Gazebo Fortress), not Gazebo Classic.

Key differences:
- SDF format instead of URDF
- `ign gazebo` command instead of `gazebo`
- Different plugin names
- ROS2 bridges via `ros_gz` packages

## Next Steps

1. Test basic movement with keyboard teleop
2. Try MCP commands via your ros2-mcp-server
3. Enable rover_controller for waypoint navigation
4. Customize the world and add more obstacles
