from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument, GroupAction, OpaqueFunction
from launch.substitutions import LaunchConfiguration
from launch.conditions import IfCondition, UnlessCondition



def noisy_controller(context, *args, **kwargs):

    use_sim_time = LaunchConfiguration("use_sim_time")
    use_python = LaunchConfiguration("use_python")
    wheel_radius = float(LaunchConfiguration("wheel_radius").perform(context))
    wheel_separation = float(LaunchConfiguration("wheel_separation").perform(context))
    wheel_radius_error = float(LaunchConfiguration("wheel_radius_error").perform(context))
    wheel_separation_error = float(LaunchConfiguration("wheel_separation_error").perform(context))


    noisy_controller_py = Node(
        package="bumperbot_controller",
        executable="noisy_controller.py",
        parameters=[
            {"wheel_radius": wheel_radius + wheel_radius_error,
             "wheel_separation": wheel_separation + wheel_separation_error,
             "use_sim_time": use_sim_time}],
        condition=IfCondition(use_python))


    noisy_controller_cpp = Node(
        package="bumperbot_controller",
        executable="noisy_controller",
        parameters=[
            {"wheel_radius": wheel_radius + wheel_radius_error,
             "wheel_separation": wheel_separation + wheel_separation_error,
             "use_sim_time": use_sim_time}],
        condition=UnlessCondition(use_python))


    return [
        noisy_controller_py,
        noisy_controller_cpp,
    ]



def generate_launch_description():

    use_sim_time_arg = DeclareLaunchArgument(
    "use_sim_time",
    default_value="True")

    # Setting False for using cpp file instead of python
    use_python_arg = DeclareLaunchArgument(
        "use_python",
        default_value="False")

    # Decide which of controller to use in bumperbot_controllers.yaml, controller_manager or DiffDriveController
    # Setting True for using our simple_velocity_controller and joint_state_broadcaster in controller_manager, instead of 
    # using DiffDriveController
    use_simple_controller_arg = DeclareLaunchArgument(
        "use_simple_controller",
        default_value="True")

    # Meaning: "I want my launch file to accept an argument called wheel_radius, and if the user doesn't provide a value, use 0.033"
    # Difference betwen Parameter and LaunchArgument is LaunchArgument for wheel_radius makes itself configurable through launch system
    wheel_radius_arg = DeclareLaunchArgument(
        "wheel_radius",
        default_value="0.033")
    
    wheel_separation_arg = DeclareLaunchArgument(
        "wheel_separation",
        default_value="0.17")


    # For adding noise error into wheel radius and wheel separation

    wheel_radius_error_arg = DeclareLaunchArgument(
        "wheel_radius_error",
        default_value="0.005")
    
    wheel_separation_error_arg = DeclareLaunchArgument(
        "wheel_separation_error",
        default_value="0.02")


    # read the runtime value
    use_sim_time = LaunchConfiguration("use_sim_time")
    use_python = LaunchConfiguration("use_python")
    wheel_radius = LaunchConfiguration("wheel_radius")
    wheel_separation = LaunchConfiguration("wheel_separation")
    use_simple_controller = LaunchConfiguration("use_simple_controller")


    joint_state_broadcaster_spawner = Node(
        package="controller_manager",
        executable="spawner",
        arguments=[
            "joint_state_broadcaster",
            "--controller-manager",
            "/controller_manager"])

    # Use DiffDriveController instead of simple_controller
    wheel_controller_spawner = Node(
        package="controller_manager",
        executable="spawner",
        arguments=["bumperbot_controller", 
                   "--controller-manager", 
                   "/controller_manager"],
        condition=UnlessCondition(use_simple_controller))


    # Using GroupAction for nodes only if use_simple_controller is True -> using our own controller implementation 
    # instead of DiffDriveController
    simple_controller = GroupAction(
        condition=IfCondition(use_simple_controller),
        actions=[
            Node(
                package="controller_manager",
                executable="spawner",
                arguments=["simple_velocity_controller", 
                           "--controller-manager", 
                           "/controller_manager"]),

            Node(
                package="bumperbot_controller",
                executable="simple_controller.py",
                parameters=[
                    {"wheel_radius": wheel_radius,
                    "wheel_separation": wheel_separation,
                    "use_sim_time": use_sim_time}],
                condition=IfCondition(use_python)),
            
            Node(
                package="bumperbot_controller",
                executable="simple_controller",
                parameters=[
                    {"wheel_radius": wheel_radius,
                    "wheel_separation": wheel_separation,
                    "use_sim_time": use_sim_time}],
                condition=UnlessCondition(use_python))]
    )


    # Mechanism to access the real time value that is assigned to our launch file, to perform calculations or 
    # check conditions
    noisy_controller_launch = OpaqueFunction(function=noisy_controller)


    
    return LaunchDescription(
        [
            use_sim_time_arg,
            use_python_arg,
            wheel_radius_arg,
            wheel_separation_arg,
            use_simple_controller_arg,
            wheel_radius_error_arg,
            wheel_separation_error_arg,
            joint_state_broadcaster_spawner,
            wheel_controller_spawner,
            simple_controller,
            noisy_controller_launch
        ]
    )