from launch import LaunchDescription
from launch.actions import ExecuteProcess
from launch_ros.actions import Node
import os

def generate_launch_description():
    pkg_share = os.path.join(os.getenv('AMENT_PREFIX_PATH').split(':')[0], 'share', 'multicopter_gazebo_sim')
    resource_path = os.path.join(pkg_share, 'hexacopter')
    model_path = os.path.join(pkg_share, 'hexacopter', 'x500.sdf')

    gazebo_cmd = ExecuteProcess(
        cmd=[
            'ign',
            'gazebo',
            model_path,
        ],
        output='screen',
        additional_env={'IGN_GAZEBO_RESOURCE_PATH': resource_path}
    )

    bridge_cmd = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=[
            '/X4/depth_camera/image@sensor_msgs/msg/Image[gz.msgs.Image',
            '/X4/cmd_vel@geometry_msgs/msg/Twist@gz.msgs.Twist'
        ],
        output='screen'
    )

    teleop_node = Node(
        package='multicopter_gazebo_sim',
        executable='teleop_keyboard',
        name='teleop_keyboard',
        output='screen',
    )

    image_node = Node(
        package='rqt_image_view',
        executable='rqt_image_view',
        name='rqt_image_view',
        arguments=['/X4/depth_camera/image'],
        output='screen',
    )

    return LaunchDescription([
        gazebo_cmd,
        bridge_cmd,
        teleop_node,
        image_node,
    ])
