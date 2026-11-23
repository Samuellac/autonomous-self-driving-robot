import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():

    # use_sim_time_arg = DeclareLaunchArgument(name="use_sim_time", default_value="True",
    #                                  description="Use simulated time"
    # )

    # joy_node node is used to read command from joystick, interpret and convert into TwistStamped in which
    # controller is reading, parameters are set such that it can work with different joystick from different producers
    joy_node = Node(
        package="joy",
        executable="joy_node",
        name="joystick",
        parameters=[os.path.join(get_package_share_directory("bumperbot_controller"), "config", "joy_config.yaml"),
                    {"use_sim_time": LaunchConfiguration("use_sim_time")}]
    )

    # joy_teleop node read from the ROS2 topic, publish velocity message to simple_controller    
    joy_teleop = Node(
        package="joy_teleop",
        executable="joy_teleop",
        parameters=[os.path.join(get_package_share_directory("bumperbot_controller"), "config", "joy_teleop.yaml"),
                    {"use_sim_time": LaunchConfiguration("use_sim_time")}],
    )

    return LaunchDescription(
        [
            # use_sim_time_arg,
            joy_teleop,
            joy_node
        ]
    )