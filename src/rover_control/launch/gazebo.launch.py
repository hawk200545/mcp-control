#!/usr/bin/env python3

import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess, RegisterEventHandler, IncludeLaunchDescription, TimerAction
from launch.event_handlers import OnProcessExit
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    
    # Directories
    pkg_rover_control = get_package_share_directory('rover_control')
    
    # Paths
    world_file = os.path.join(pkg_rover_control, 'worlds', 'rover_world.world')
    sdf_file = os.path.join(pkg_rover_control, 'urdf', 'rover.sdf')
    
    # Launch Ignition Gazebo with the world
    ign_gazebo = ExecuteProcess(
        cmd=['ign', 'gazebo', '-r', world_file],
        output='screen'
    )
    
    # Spawn the rover
    spawn_rover = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=[
            '-file', sdf_file,
            '-name', 'rover',
            '-x', '0.0',
            '-y', '0.0',
            '-z', '0.2'
        ],
        output='screen'
    )
    
    # Bridge for cmd_vel
    bridge_cmd_vel = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=[
            '/cmd_vel@geometry_msgs/msg/Twist@ignition.msgs.Twist'
        ],
        output='screen'
    )
    
    # Bridge for odometry
    bridge_odom = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=[
            '/odom@nav_msgs/msg/Odometry@ignition.msgs.Odometry'
        ],
        output='screen',
        remappings=[
            ('/odom', '/odom')
        ]
    )
    
    # Bridge for lidar
    bridge_lidar = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=[
            '/scan@sensor_msgs/msg/LaserScan@ignition.msgs.LaserScan'
        ],
        output='screen'
    )
    
    # Bridge for camera
    bridge_camera = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=[
            '/camera@sensor_msgs/msg/Image@ignition.msgs.Image'
        ],
        output='screen',
        remappings=[
            ('/camera', '/camera/image_raw')
        ]
    )
    
    # Bridge for TF
    bridge_tf = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=[
            '/tf@tf2_msgs/msg/TFMessage@ignition.msgs.Pose_V'
        ],
        output='screen'
    )
    
    return LaunchDescription([
        ign_gazebo,
        TimerAction(
            period=5.0,
            actions=[spawn_rover]
        ),
        bridge_cmd_vel,
        bridge_odom,
        bridge_lidar,
        bridge_camera,
        # bridge_tf,  # May need adjustment
    ])
