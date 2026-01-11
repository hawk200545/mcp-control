#!/usr/bin/env python3

import os
from launch import LaunchDescription
from launch_ros.actions import Node
from launch.substitutions import LaunchConfiguration


def generate_launch_description():
    """
    Launch file to start rover controller and MCP bridge.
    Use this after Gazebo is already running.
    """
    
    use_sim_time = LaunchConfiguration('use_sim_time', default='true')
    
    # Rover controller node
    rover_controller = Node(
        package='rover_control',
        executable='rover_controller.py',
        name='rover_controller',
        output='screen',
        parameters=[{'use_sim_time': use_sim_time}]
    )
    
    # MCP bridge node
    mcp_bridge = Node(
        package='rover_control',
        executable='mcp_bridge.py',
        name='mcp_bridge',
        output='screen',
        parameters=[{'use_sim_time': use_sim_time}]
    )
    
    return LaunchDescription([
        rover_controller,
        mcp_bridge
    ])
