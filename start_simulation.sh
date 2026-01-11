#!/bin/bash

# Start Ignition Fortress simulation with rover

echo "Starting Rover Simulation with Ignition Fortress..."
echo ""

cd /home/hawk45/code/mcp-control

# Source ROS2 and workspace
source /opt/ros/humble/setup.bash
source install/setup.bash

# Launch Ignition Gazebo with rover
echo "Launching Ignition Fortress with rover..."
echo ""
echo "This will:"
echo "  - Start Ignition Gazebo simulator"
echo "  - Spawn the rover at origin"
echo "  - Enable differential drive controller"
echo "  - Start camera and lidar sensors"
echo "  - Bridge ROS2 topics"
echo ""
echo "After simulation starts, you can:"
echo "  1. Use keyboard teleop to drive (run in another terminal):"
echo "     ros2 run teleop_twist_keyboard teleop_twist_keyboard"
echo ""
echo "  2. Use MCP to control (via your ros2-mcp-server)"
echo ""
echo "  3. Send velocity commands directly:"
echo "     ros2 topic pub /cmd_vel geometry_msgs/msg/Twist ..."
echo ""

ros2 launch rover_control gazebo.launch.py
