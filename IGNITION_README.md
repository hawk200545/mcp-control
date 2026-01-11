# Rover Control Package - Ignition Fortress Edition

## ✅ Successfully Configured for Ignition Fortress

The rover package has been updated to work with **Ignition Fortress** (Gazebo 6.17.0).

## What Changed

### From Gazebo Classic → To Ignition Fortress

1. **Model Format**: URDF → SDF
   - Created `rover.sdf` with native Ignition format
   - Direct support for Ignition plugins

2. **World Format**: Gazebo .world → Ignition SDF
   - Updated with Ignition physics and sensor plugins
   - Compatible lighting and environment

3. **Launch System**: gazebo_ros → ros_gz
   - ROS2 bridge for all topics
   - Proper Ignition command integration

4. **Dependencies**: Updated `package.xml`
   - `ros_gz_sim` - Ignition integration
   - `ros_gz_bridge` - ROS2 ↔ Ignition bridge
   - `ros_gz_image` - Image transport

## Files Created/Updated

### New Files
- ✅ `urdf/rover.sdf` - Ignition SDF model
- ✅ Updated `worlds/rover_world.world` - Ignition world
- ✅ Updated `launch/gazebo.launch.py` - Ignition launcher

### Updated Files
- ✅ `package.xml` - New dependencies
- ✅ `start_simulation.sh` - Ignition commands
- ✅ `QUICK_REFERENCE.md` - Ignition guide

## Quick Test

```bash
# 1. Start simulation
./start_simulation.sh

# 2. In another terminal, test movement
source install/setup.bash
ros2 topic pub /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.3}}" -1

# 3. Check topics
ros2 topic list
# Should see: /cmd_vel, /odom, /scan, /camera/image_raw
```

## ROS2 Topic Bridges

The launch file automatically bridges these topics:

| Ignition Topic | ROS2 Topic | Message Type |
|---------------|------------|--------------|
| `/cmd_vel` | `/cmd_vel` | Twist |
| `/odom` | `/odom` | Odometry |
| `/scan` | `/scan` | LaserScan |
| `/camera` | `/camera/image_raw` | Image |

## Using with MCP

Your existing `ros2-mcp-server` works perfectly:

```python
# Example 1: Move forward
mcp_ros2-mcp-server_publish_message(
    topic="/cmd_vel",
    message_type="geometry_msgs/msg/Twist",
    data={"linear": {"x": 0.5}},
    duration=2.0
)

# Example 2: Get camera feed
image = mcp_ros2-mcp-server_get_camera_image(
    topic="/camera/image_raw",
    encoding="jpeg"
)

# Example 3: Monitor position
mcp_ros2-mcp-server_subscribe_topic(topic="/odom")
data = mcp_ros2-mcp-server_get_messages(topic="/odom", count=1)
```

## Verification Status

✅ Package builds successfully  
✅ SDF model validated  
✅ World file validated  
✅ Dependencies updated  
✅ Launch files configured  
✅ ROS2 bridges ready  

## Ready to Run!

Everything is configured. Try it now:

```bash
./start_simulation.sh
```

The Ignition GUI will open with your rover ready to drive!
