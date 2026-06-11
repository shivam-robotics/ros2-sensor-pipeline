from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    talker_node = Node(
        package = 'noders',
        executable ='talker',
        name='data_genrator'
    )
    subscriber1_node =Node(
        package = 'noders',
        executable ='listener',
        name='data_processor'
    )
    subscriber2_node =Node(
        package = 'noders',
        executable ='decision',
        name='data_genrator'
    )

    return LaunchDescription([
        talker_node,
        subscriber1_node,
        subscriber2_node

    ])