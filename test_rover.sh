#!/bin/bash

# Test rover control package
# This script verifies that all components are working

echo "=================================================="
echo "Rover Control Package Test Suite"
echo "=================================================="
echo ""

# Source ROS2
source /opt/ros/humble/setup.bash
source install/setup.bash

echo "1. Checking package installation..."
if ros2 pkg list | grep -q "rover_control"; then
    echo "   ✓ rover_control package found"
else
    echo "   ✗ rover_control package NOT found"
    exit 1
fi

echo ""
echo "2. Checking URDF files..."
URDF_FILE="src/rover_control/urdf/rover.urdf.xacro"
if [ -f "$URDF_FILE" ]; then
    echo "   ✓ URDF file exists"
    
    # Process xacro to check for errors
    echo "   - Processing xacro..."
    if xacro "$URDF_FILE" > /tmp/rover_test.urdf 2>&1; then
        echo "   ✓ URDF xacro processing successful"
        
        # Check URDF validity (if check_urdf is available)
        if command -v check_urdf &> /dev/null; then
            echo "   - Validating URDF..."
            if check_urdf /tmp/rover_test.urdf; then
                echo "   ✓ URDF is valid"
            else
                echo "   ✗ URDF validation failed"
            fi
        else
            echo "   - check_urdf not available, skipping validation"
        fi
    else
        echo "   ✗ URDF xacro processing failed"
    fi
else
    echo "   ✗ URDF file NOT found"
fi

echo ""
echo "3. Checking launch files..."
if [ -f "install/rover_control/share/rover_control/launch/gazebo.launch.py" ]; then
    echo "   ✓ gazebo.launch.py installed"
else
    echo "   ✗ gazebo.launch.py NOT found"
fi

if [ -f "install/rover_control/share/rover_control/launch/rover_control.launch.py" ]; then
    echo "   ✓ rover_control.launch.py installed"
else
    echo "   ✗ rover_control.launch.py NOT found"
fi

echo ""
echo "4. Checking Python scripts..."
if [ -f "install/rover_control/lib/rover_control/rover_controller.py" ]; then
    echo "   ✓ rover_controller.py installed"
else
    echo "   ✗ rover_controller.py NOT found"
fi

if [ -f "install/rover_control/lib/rover_control/mcp_bridge.py" ]; then
    echo "   ✓ mcp_bridge.py installed"
else
    echo "   ✗ mcp_bridge.py NOT found"
fi

echo ""
echo "5. Checking world files..."
if [ -f "install/rover_control/share/rover_control/worlds/rover_world.world" ]; then
    echo "   ✓ rover_world.world installed"
else
    echo "   ✗ rover_world.world NOT found"
fi

echo ""
echo "=================================================="
echo "Test Summary"
echo "=================================================="
echo ""
echo "To run the simulation:"
echo "  bash -c 'source install/setup.bash && ros2 launch rover_control gazebo.launch.py'"
echo ""
echo "To control the rover manually:"
echo "  bash -c 'source install/setup.bash && ros2 run teleop_twist_keyboard teleop_twist_keyboard'"
echo ""
echo "To test with MCP (using existing ros2-mcp-server):"
echo "  # In your MCP server, use publish_message tool:"
echo "  topic='/cmd_vel'"
echo "  message_type='geometry_msgs/msg/Twist'"
echo "  data={'linear': {'x': 0.5}, 'angular': {'z': 0.0}}"
echo ""
