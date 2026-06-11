import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64 
from std_msgs.msg import String
import numpy as np

class Subscriber(Node):
    def __init__(self):
        super().__init__('decision_node')
        self.subscription = self.create_subscription(
            Float64,
            'Data_process',
            self.listen,
            10
        )
        self.subscription
        self.publis = self.create_publisher(String , 'robot_command',10)
    
    def listen(self,msg):
        self.get_logger().info(f'Data imported {msg.data :.2f}')
        a_msg = String()
        if msg.data < 20:
            self.get_logger().info("STOP")
            a_msg.data = "STOP"
            self.publis.publish(a_msg)
        elif msg.data >20 and msg.data <50 :
            self.get_logger().info("SLOW DOWN")
            a_msg.data = "SLOW DOWN"
            self.publis.publish(a_msg)
        else :
            self.get_logger().info("GO")
            a_msg.data = "GO"
            self.publis.publish(a_msg)

def main(args =None):
    rclpy.init(args =args)
    node = Subscriber()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
            

