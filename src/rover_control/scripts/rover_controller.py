#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist, PoseStamped
from nav_msgs.msg import Odometry
import math


class RoverController(Node):
    """
    Simple rover controller that can navigate to waypoints.
    Subscribes to goal poses and publishes velocity commands.
    """
    
    def __init__(self):
        super().__init__('rover_controller')
        
        # Publishers
        self.cmd_vel_pub = self.create_publisher(Twist, '/cmd_vel', 10)
        
        # Subscribers
        self.odom_sub = self.create_subscription(
            Odometry, '/odom', self.odom_callback, 10)
        self.goal_sub = self.create_subscription(
            PoseStamped, '/goal_pose', self.goal_callback, 10)
        
        # State variables
        self.current_pose = None
        self.goal_pose = None
        self.goal_tolerance = 0.2  # meters
        self.angle_tolerance = 0.1  # radians
        
        # Control parameters
        self.max_linear_speed = 0.5  # m/s
        self.max_angular_speed = 1.0  # rad/s
        self.kp_linear = 0.5
        self.kp_angular = 2.0
        
        # Timer for control loop
        self.control_timer = self.create_timer(0.1, self.control_loop)
        
        self.get_logger().info('Rover controller initialized')
        self.get_logger().info('Listening for goals on /goal_pose')
        self.get_logger().info('Publishing commands to /cmd_vel')
    
    def odom_callback(self, msg):
        """Update current pose from odometry."""
        self.current_pose = msg.pose.pose
    
    def goal_callback(self, msg):
        """Receive new goal pose."""
        self.goal_pose = msg.pose
        self.get_logger().info(
            f'New goal received: x={self.goal_pose.position.x:.2f}, '
            f'y={self.goal_pose.position.y:.2f}')
    
    def control_loop(self):
        """Main control loop - runs at 10 Hz."""
        if self.current_pose is None or self.goal_pose is None:
            return
        
        # Calculate distance to goal
        dx = self.goal_pose.position.x - self.current_pose.position.x
        dy = self.goal_pose.position.y - self.current_pose.position.y
        distance = math.sqrt(dx**2 + dy**2)
        
        # Check if goal reached
        if distance < self.goal_tolerance:
            self.get_logger().info('Goal reached!')
            self.stop_rover()
            self.goal_pose = None
            return
        
        # Calculate desired heading
        desired_yaw = math.atan2(dy, dx)
        
        # Get current yaw from quaternion
        current_yaw = self.quaternion_to_yaw(self.current_pose.orientation)
        
        # Calculate angle error
        angle_error = self.normalize_angle(desired_yaw - current_yaw)
        
        # Create velocity command
        cmd = Twist()
        
        # Angular velocity (turn towards goal)
        cmd.angular.z = self.kp_angular * angle_error
        cmd.angular.z = max(-self.max_angular_speed, 
                           min(self.max_angular_speed, cmd.angular.z))
        
        # Linear velocity (move forward if roughly aligned)
        if abs(angle_error) < 0.5:  # Only move forward if aligned within ~30 degrees
            cmd.linear.x = self.kp_linear * distance
            cmd.linear.x = max(0, min(self.max_linear_speed, cmd.linear.x))
        else:
            cmd.linear.x = 0.0
        
        # Publish command
        self.cmd_vel_pub.publish(cmd)
    
    def stop_rover(self):
        """Stop the rover."""
        cmd = Twist()
        self.cmd_vel_pub.publish(cmd)
    
    @staticmethod
    def quaternion_to_yaw(q):
        """Convert quaternion to yaw angle."""
        siny_cosp = 2 * (q.w * q.z + q.x * q.y)
        cosy_cosp = 1 - 2 * (q.y * q.y + q.z * q.z)
        return math.atan2(siny_cosp, cosy_cosp)
    
    @staticmethod
    def normalize_angle(angle):
        """Normalize angle to [-pi, pi]."""
        while angle > math.pi:
            angle -= 2 * math.pi
        while angle < -math.pi:
            angle += 2 * math.pi
        return angle


def main(args=None):
    rclpy.init(args=args)
    controller = RoverController()
    
    try:
        rclpy.spin(controller)
    except KeyboardInterrupt:
        pass
    finally:
        controller.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
