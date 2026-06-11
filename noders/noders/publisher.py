import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64
import numpy as np

rng = np.random.default_rng()
data = rng.normal(loc=50, scale=10, size=100)
index = np.random.choice(len(data),5,replace=False)
values = np.random.choice([0,500],size = 5)
data[index]=values

class SimplePublisher(Node):
    def __init__(self):
        super().__init__("publishing_node")
        self.publisher = self.create_publisher(Float64, "Data", 10)
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.counter = 0

    # Indented 4 spaces so it belongs to the SimplePublisher class
    def timer_callback(self):
        if self.counter >= len(data):
            self.get_logger().info('Publishing: all data is published')
            return
            
        msg = Float64()
        msg.data = float(data[self.counter])
        self.publisher.publish(msg)
        self.get_logger().info(f'Publishing: {msg.data:.2f}')
        self.counter += 1

def main(args=None):
    rclpy.init(args=args)
    node = SimplePublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
