#!/usr/bin/env python3
"""
MCP Rover Command Examples

This script demonstrates how to control the rover using the MCP ROS2 server tools.
These are example commands that show integration between MCP and the rover.

Your existing ros2-mcp-server provides these tools:
- publish_message: Publish to any ROS2 topic
- subscribe_topic: Subscribe and buffer messages
- get_messages: Get buffered messages
- get_camera_image: Get camera images
"""

import time


class MCPRoverCommands:
    """Example commands for controlling rover via MCP."""
    
    def __init__(self):
        """Initialize MCP rover interface."""
        print("MCP Rover Commands initialized")
        print("Use these patterns with your ros2-mcp-server")
    
    def move_forward(self, speed=0.5, duration=2.0):
        """Move rover forward."""
        print(f"\n=== Move Forward ===")
        print(f"Speed: {speed} m/s, Duration: {duration}s")
        print("\nMCP Command:")
        print(f"""
mcp_ros2-mcp-server_publish_message(
    topic="/cmd_vel",
    message_type="geometry_msgs/msg/Twist",
    data={{
        "linear": {{"x": {speed}, "y": 0.0, "z": 0.0}},
        "angular": {{"x": 0.0, "y": 0.0, "z": 0.0}}
    }},
    duration={duration}
)
        """)
    
    def turn_left(self, angular_speed=0.5, duration=2.0):
        """Turn rover left."""
        print(f"\n=== Turn Left ===")
        print(f"Angular Speed: {angular_speed} rad/s, Duration: {duration}s")
        print("\nMCP Command:")
        print(f"""
mcp_ros2-mcp-server_publish_message(
    topic="/cmd_vel",
    message_type="geometry_msgs/msg/Twist",
    data={{
        "linear": {{"x": 0.0, "y": 0.0, "z": 0.0}},
        "angular": {{"x": 0.0, "y": 0.0, "z": {angular_speed}}}
    }},
    duration={duration}
)
        """)
    
    def turn_right(self, angular_speed=0.5, duration=2.0):
        """Turn rover right."""
        print(f"\n=== Turn Right ===")
        print(f"Angular Speed: {angular_speed} rad/s, Duration: {duration}s")
        print("\nMCP Command:")
        print(f"""
mcp_ros2-mcp-server_publish_message(
    topic="/cmd_vel",
    message_type="geometry_msgs/msg/Twist",
    data={{
        "linear": {{"x": 0.0, "y": 0.0, "z": 0.0}},
        "angular": {{"x": 0.0, "y": 0.0, "z": {-angular_speed}}}
    }},
    duration={duration}
)
        """)
    
    def stop(self):
        """Stop rover."""
        print(f"\n=== Stop ===")
        print("\nMCP Command:")
        print("""
mcp_ros2-mcp-server_publish_message(
    topic="/cmd_vel",
    message_type="geometry_msgs/msg/Twist",
    data={
        "linear": {"x": 0.0, "y": 0.0, "z": 0.0},
        "angular": {"x": 0.0, "y": 0.0, "z": 0.0}
    },
    duration=0.5
)
        """)
    
    def go_to_goal(self, x=5.0, y=5.0):
        """Send rover to goal position."""
        print(f"\n=== Go to Goal ===")
        print(f"Target: ({x}, {y})")
        print("\nMCP Command:")
        print(f"""
mcp_ros2-mcp-server_publish_message(
    topic="/goal_pose",
    message_type="geometry_msgs/msg/PoseStamped",
    data={{
        "header": {{"frame_id": "map"}},
        "pose": {{
            "position": {{"x": {x}, "y": {y}, "z": 0.0}},
            "orientation": {{"w": 1.0, "x": 0.0, "y": 0.0, "z": 0.0}}
        }}
    }}
)
        """)
    
    def get_position(self):
        """Get rover's current position."""
        print(f"\n=== Get Position ===")
        print("\nMCP Commands:")
        print("""
# First, subscribe to odometry
mcp_ros2-mcp-server_subscribe_topic(
    topic="/odom",
    buffer_size=10
)

# Then get the latest message
messages = mcp_ros2-mcp-server_get_messages(
    topic="/odom",
    count=1
)

# Extract position from message
position = messages[0]['pose']['pose']['position']
print(f"Rover at: x={position['x']:.2f}, y={position['y']:.2f}")
        """)
    
    def get_camera_image(self):
        """Get camera image from rover."""
        print(f"\n=== Get Camera Image ===")
        print("\nMCP Command:")
        print("""
image_base64 = mcp_ros2-mcp-server_get_camera_image(
    topic="/camera/image_raw",
    encoding="jpeg"
)

# The image is returned as base64-encoded JPEG
# You can analyze it with vision models
        """)
    
    def get_lidar_scan(self):
        """Get lidar scan data."""
        print(f"\n=== Get Lidar Scan ===")
        print("\nMCP Commands:")
        print("""
# Subscribe to lidar
mcp_ros2-mcp-server_subscribe_topic(
    topic="/scan",
    buffer_size=5
)

# Get latest scan
scans = mcp_ros2-mcp-server_get_messages(
    topic="/scan",
    count=1
)

# Process scan data
scan = scans[0]
ranges = scan['ranges']
min_distance = min([r for r in ranges if r > 0.1])  # Ignore very close readings
print(f"Closest obstacle: {min_distance:.2f}m")
        """)
    
    def drive_square(self):
        """Drive in a square pattern."""
        print(f"\n=== Drive Square Pattern ===")
        print("\nSequence of MCP Commands:")
        print("""
# Move forward
publish_message(topic="/cmd_vel", message_type="geometry_msgs/msg/Twist",
    data={"linear": {"x": 0.5}, "angular": {"z": 0.0}}, duration=4.0)

# Turn 90 degrees left
publish_message(topic="/cmd_vel", message_type="geometry_msgs/msg/Twist",
    data={"linear": {"x": 0.0}, "angular": {"z": 0.785}}, duration=2.0)

# Move forward
publish_message(topic="/cmd_vel", message_type="geometry_msgs/msg/Twist",
    data={"linear": {"x": 0.5}, "angular": {"z": 0.0}}, duration=4.0)

# Turn 90 degrees left
publish_message(topic="/cmd_vel", message_type="geometry_msgs/msg/Twist",
    data={"linear": {"x": 0.0}, "angular": {"z": 0.785}}, duration=2.0)

# Repeat 2 more times...
        """)


def main():
    """Print example MCP commands for rover control."""
    print("=" * 70)
    print("MCP Rover Control Examples")
    print("=" * 70)
    print("\nThese examples show how to use your existing ros2-mcp-server")
    print("to control the rover in Gazebo simulation.")
    print()
    
    rover = MCPRoverCommands()
    
    # Show all examples
    rover.move_forward(speed=0.5, duration=2.0)
    rover.turn_left(angular_speed=0.5, duration=2.0)
    rover.turn_right(angular_speed=0.5, duration=2.0)
    rover.stop()
    rover.go_to_goal(x=5.0, y=5.0)
    rover.get_position()
    rover.get_camera_image()
    rover.get_lidar_scan()
    rover.drive_square()
    
    print("\n" + "=" * 70)
    print("Usage Tips:")
    print("=" * 70)
    print("""
1. Start Gazebo simulation first:
   bash -c 'source install/setup.bash && ros2 launch rover_control gazebo.launch.py'

2. Optionally start rover controller:
   bash -c 'source install/setup.bash && ros2 launch rover_control rover_control.launch.py'

3. Use your MCP server tools to send commands (examples shown above)

4. Monitor topics:
   ros2 topic list
   ros2 topic echo /odom
   ros2 topic echo /scan
    """)


if __name__ == '__main__':
    main()
