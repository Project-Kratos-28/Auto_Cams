from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def _camera_node(context):
    parameters = [LaunchConfiguration('params_file')]
    # Only override the YAML's stream.destination_host when one is given on the command line
    destination_host = LaunchConfiguration('destination_host').perform(context)
    if destination_host:
        parameters.append({'stream.destination_host': destination_host})

    return [Node(
        package='kratos_cameras',
        executable='basic_node',
        name='camera_stream_node',
        output='screen',
        parameters=parameters,
    )]


def generate_launch_description():
    default_params_file = PathJoinSubstitution([
        FindPackageShare('kratos_cameras'),
        'config',
        'camera_profiles.yaml'
    ])

    params_file_arg = DeclareLaunchArgument(
        'params_file',
        default_value=default_params_file,
        description='Path to camera profile parameters file'
    )

    destination_host_arg = DeclareLaunchArgument(
        'destination_host',
        default_value='',
        description='IP of the machine running the GUI (H265/UDP target); '
                    'empty uses stream.destination_host from params_file'
    )

    return LaunchDescription([
        params_file_arg,
        destination_host_arg,
        OpaqueFunction(function=_camera_node),
    ])
