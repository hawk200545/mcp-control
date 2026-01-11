# Rover Control Package

A complete ROS2 package for controlling a 4-wheel differential drive rover in Gazebo simulation with MCP integration.

## Features

- **URDF Model**: Complete rover model with chassis, wheels, camera, and lidar
- **Gazebo Simulation**: Realistic physics simulation with obstacle environment
- **Differential Drive Controller**: Built-in velocity control via `/cmd_vel` topic
- **Waypoint Navigation**: Autonomous navigation to goal poses
- **MCP Bridge**: Interface for Model Context Protocol integration
- **Sensor Suite**: Camera and 2D lidar for perception

## Package Structure

```
rover_control/
├── urdf/                      # Robot description files
│   ├── rover.urdf.xacro      # Main URDF model
│   ├── rover_gazebo.xacro    # Gazebo plugins
│   └── materials.xacro       # Visual materials
├── worlds/                    # Gazebo world files
│   └── rover_world.world     # Environment with obstacles
├── launch/                    # Launch files
│   ├── gazebo.launch.py      # Start Gazebo simulation
│   └── rover_control.launch.py  # Start controllers
├── scripts/                   # Python nodes
│   ├── rover_controller.py   # Waypoint navigation
│   └── mcp_bridge.py         # MCP integration
└── config/                    # Configuration files
```

## Building the Package

```bash
cd /home/hawk45/code/mcp-control
source /opt/ros/humble/setup.bash
colcon build --packages-select rover_control --symlink-install
source install/setup.bash
```

## Running the Simulation

### 1. Start Gazebo with the Rover

```bash
source install/setup.bash
ros2 launch rover_control gazebo.launch.py
```

This will:
- Launch Gazebo with the rover world
- Spawn the rover at origin
- Start the differential drive controller
- Publish robot state

### 2. Start Rover Controller and MCP Bridge (Optional)

In a new terminal:

```bash
source install/setup.bash
ros2 launch rover_control rover_control.launch.py
```

## Controlling the Rover

### Manual Control (Keyboard Teleop)

```bash
# Install if not already available
sudo apt-get install ros-humble-teleop-twist-keyboard

# Run teleop
source install/setup.bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
```

### Velocity Commands (Programmatic)

Publish directly to `/cmd_vel`:

```bash
# Move forward
ros2 topic pub /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.5}, angular: {z: 0.0}}"

# Turn in place
ros2 topic pub /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.0}, angular: {z: 0.5}}"

# Stop
ros2 topic pub /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.0}, angular: {z: 0.0}}"
```

### Waypoint Navigation

Send a goal pose to the rover controller:

```bash
ros2 topic pub /goal_pose geometry_msgs/msg/PoseStamped "{
  header: {frame_id: 'map'},
  pose: {
    position: {x: 5.0, y: 5.0, z: 0.0},
    orientation: {w: 1.0}
  }
}"
```

## MCP Integration

The `mcp_bridge.py` node provides integration points for your MCP server:

### Publishing Commands from MCP

Your MCP server can publish velocity commands to:
- **Topic**: `/mcp/cmd_vel`
- **Type**: `geometry_msgs/msg/Twist`

The bridge will forward these to the rover's main `/cmd_vel` topic.

### Querying Rover State

Subscribe to these topics from your MCP server:
- `/odom` - Odometry (position, velocity)
- `/scan` - Lidar data
- `/camera/image_raw` - Camera images

### Integration with Existing MCP Server

Based on your conversation history, you have a `ros2-mcp-server` that provides:
- `publish_message` - Publish to any ROS2 topic
- `subscribe_topic` - Subscribe to topics
- `get_messages` - Get buffered messages
- `get_camera_image` - Get camera images

You can use these tools to control the rover:

```python
# Example: Move rover forward using MCP
mcp_ros2-mcp-server_publish_message(
    topic="/cmd_vel",
    message_type="geometry_msgs/msg/Twist",
    data={"linear": {"x": 0.5}, "angular": {"z": 0.0}},
    duration=2.0
)

# Subscribe to odometry
mcp_ros2-mcp-server_subscribe_topic(
    topic="/odom",
    buffer_size=10
)

# Get rover position
messages = mcp_ros2-mcp-server_get_messages(
    topic="/odom",
    count=1
)

# Get camera image
image = mcp_ros2-mcp-server_get_camera_image(
    topic="/camera/image_raw",
    encoding="jpeg"
)
```

## Available ROS2 Topics

After launching, you can inspect available topics:

```bash
ros2 topic list
```

Key topics:
- `/cmd_vel` - Velocity commands (input)
- `/odom` - Odometry data (output)
- `/scan` - Lidar scans (output)
- `/camera/image_raw` - Camera images (output)
- `/goal_pose` - Navigation goals (input)
- `/mcp/cmd_vel` - MCP velocity commands (input)

## Rover Specifications

- **Dimensions**: 0.5m length × 0.3m width × 0.15m height
- **Wheel Configuration**: 4-wheel differential drive
- **Wheel Diameter**: 0.2m (0.1m radius)
- **Wheel Separation**: 0.4m
- **Max Linear Speed**: 0.5 m/s
- **Max Angular Speed**: 1.0 rad/s
- **Sensors**:
  - Front-facing camera (640×480, 30 Hz)
  - 360° lidar (10 Hz, 30m range)

## Visualization with RViz2

To visualize the rover and sensor data:

```bash
ros2 run rviz2 rviz2
```

Add displays for:
- RobotModel (topic: `/robot_description`)
- LaserScan (topic: `/scan`)
- Camera (topic: `/camera/image_raw`)
- Odometry (topic: `/odom`)

## Troubleshooting

### Rover not moving
- Check that Gazebo is running
- Verify `/cmd_vel` topic is receiving messages: `ros2 topic echo /cmd_vel`
- Check that differential drive plugin loaded successfully

### Sensors not publishing
- Verify topics exist: `ros2 topic list`
- Check Gazebo plugins loaded: Look for camera and lidar in Gazebo GUI

### Build errors
- Ensure all dependencies installed: `rosdep install --from-paths src --ignore-src -r -y`
- Source ROS2 setup: `source /opt/ros/humble/setup.bash`

## Next Steps

1. **Custom Environments**: Modify `worlds/rover_world.world` to create custom scenarios
2. **Advanced Navigation**: Implement Nav2 for SLAM and autonomous navigation
3. **MCP Tools**: Create custom MCP tools for high-level rover commands
4. **Sensor Processing**: Add perception nodes for object detection using camera/lidar data

## License

MIT
