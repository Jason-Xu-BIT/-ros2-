import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    ws = os.path.expanduser("~/ros2_ws/src/yolo11_onnx_infer")

    video_path = LaunchConfiguration(
        "video_path",
        default=os.path.join(ws, "videos", "test.MP4"),
    )

    return LaunchDescription([
        DeclareLaunchArgument(
            "video_path",
            default_value=os.path.join(ws, "videos", "test.MP4"),
            description="Assignment test video",
        ),

        Node(
            package="yolo11_onnx_infer",
            executable="yolo11_onnx_infer_node",
            name="yolo11_onnx_infer_node",
            output="screen",
            parameters=[{"video_path": video_path}],
        ),
    ])
