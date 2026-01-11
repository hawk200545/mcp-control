#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist, PoseStamped
from nav_msgs.msg import Odometry
from sensor_msgs.msg import Image, LaserScan
import json


class MCPBridge(Node):
    """
    MCP Bridge for Rover Control
    
    This node provides an interface between MCP (Model Context Protocol) 
    and the ROS2 rover. It allows MCP tools to:
    - Send velocity commands
    - Send goal positions
    - Query rover state
    - Access sensor data
    
    To integrate with your existing MCP server, this node exposes:
    1. ROS2 subscribers for sensor data
    2. ROS2 publishers for commands  
    3. Service endpoints (can be added as needed)
    
    You can extend this with MCP server tools or create a separate
    MCP server that communicates with this node via ROS2 topics.
    """
    
    def __init__(self):
        super().__init__('mcp_bridge')
        
        # Publishers
        self.cmd_vel_pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.goal_pub = self.create_publisher(PoseStamped, '/goal_pose', 10)
        
        # Subscribers
        self.odom_sub = self.create_subscription(
            Odometry, '/odom', self.odom_callback, 10)
        self.scan_sub = self.create_subscription(
            LaserScan, '/scan', self.scan_callback, 10)
        self.camera_sub = self.create_subscription(
            Image, '/camera/image_raw', self.camera_callback, 10)
        
        # State storage (for MCP queries)
        self.latest_odom = None
        self.latest_scan = None
        self.latest_image = None
        
        # Example: Subscribe to MCP command topic
        # You can publish to this from your MCP server
        self.mcp_cmd_sub = self.create_subscription(
            Twist, '/mcp/cmd_vel', self.mcp_cmd_callback, 10)
        
        self.get_logger().info('MCP Bridge initialized')
        self.get_logger().info('Ready to bridge MCP commands to rover')
        self.get_logger().info('')
        self.get_logger().info('MCP Integration Points:')
        self.get_logger().info('  - Subscribe to /mcp/cmd_vel to send velocity commands')
        self.get_logger().info('  - Publish to /goal_pose to send navigation goals')
        self.get_logger().info('  - Query /odom for current position')
        self.get_logger().info('  - Query /scan for lidar data')
        self.get_logger().info('  - Query /camera/image_raw for camera images')
    
    def odom_callback(self, msg):
        """Store latest odometry."""
        self.latest_odom = msg
        
        # You can publish this to MCP server if needed
        # For example, create a state summary
        if hasattr(self, '_state_timer'):
            return
        
        # Log state periodically
        self._state_timer = self.create_timer(1.0, self.publish_state_summary)
    
    def scan_callback(self, msg):
        """Store latest lidar scan."""
        self.latest_scan = msg
    
    def camera_callback(self, msg):
        """Store latest camera image."""
        self.latest_image = msg
    
    def mcp_cmd_callback(self, msg):
        """
        Receive velocity command from MCP and forward to rover.
        Your MCP server should publish Twist messages to /mcp/cmd_vel
        """
        self.get_logger().info(
            f'MCP command received: linear={msg.linear.x:.2f}, '
            f'angular={msg.angular.z:.2f}')
        
        # Forward to rover
        self.cmd_vel_pub.publish(msg)
    
    def publish_state_summary(self):
        """
        Periodically log rover state.
        You can modify this to publish to your MCP server instead.
        """
        if self.latest_odom is None:
            return
        
        pos = self.latest_odom.pose.pose.position
        vel = self.latest_odom.twist.twist
        
        state = {
            'position': {
                'x': pos.x,
                'y': pos.y,
                'z': pos.z
            },
            'velocity': {
                'linear': vel.linear.x,
                'angular': vel.angular.z
            }
        }
        
        # Log state (or send to MCP server)
        self.get_logger().info(
            f'Rover state: x={pos.x:.2f}m, y={pos.y:.2f}m, '
            f'v={vel.linear.x:.2f}m/s',
            throttle_duration_sec=2.0)
    
    def send_goal(self, x, y, yaw=0.0):
        """
        Send navigation goal to rover controller.
        This can be called from MCP tool implementations.
        """
        goal = PoseStamped()
        goal.header.stamp = self.get_clock().now().to_msg()
        goal.header.frame_id = 'map'
        goal.pose.position.x = x
        goal.pose.position.y = y
        goal.pose.position.z = 0.0
        
        # Convert yaw to quaternion (simplified for 2D)
        import math
        goal.pose.orientation.w = math.cos(yaw / 2.0)
        goal.pose.orientation.z = math.sin(yaw / 2.0)
        
        self.goal_pub.publish(goal)
        self.get_logger().info(f'Goal sent to rover: ({x:.2f}, {y:.2f})')
    
    def send_velocity(self, linear_x, angular_z):
        """
        Send velocity command to rover.
        This can be called from MCP tool implementations.
        """
        cmd = Twist()
        cmd.linear.x = linear_x
        cmd.angular.z = angular_z
        self.cmd_vel_pub.publish(cmd)
    
    def get_rover_state(self):
        """
        Get current rover state for MCP queries.
        Returns dict with position, velocity, and sensor data status.
        """
        if self.latest_odom is None:
            return None
        
        pos = self.latest_odom.pose.pose.position
        vel = self.latest_odom.twist.twist
        
        return {
            'position': {'x': pos.x, 'y': pos.y, 'z': pos.z},
            'velocity': {
                'linear_x': vel.linear.x,
                'angular_z': vel.angular.z
            },
            'has_lidar': self.latest_scan is not None,
            'has_camera': self.latest_image is not None
        }


def main(args=None):
    rclpy.init(args=args)
    bridge = MCPBridge()
    
    try:
        rclpy.spin(bridge)
    except KeyboardInterrupt:
        pass
    finally:
        bridge.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
