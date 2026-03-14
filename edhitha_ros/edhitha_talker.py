import rclpy
from rclpy.node import Node

from std_msgs.msg import String


class EdhithaTalker(Node):

    def __init__(self):
        super().__init__('edhitha_talker')

        self.publisher_ = self.create_publisher(String, 'edhitha_topic', 10)

        timer_period = 1.0
        self.timer = self.create_timer(timer_period, self.publish_message)

        self.counter = 0

    def publish_message(self):
        msg = String()
        msg.data = 'Hello from Edhitha node: %d' % self.counter
        self.publisher_.publish(msg)

        self.get_logger().info('Publishing: "%s"' % msg.data)

        self.counter += 1


def main(args=None):
    rclpy.init(args=args)

    node = EdhithaTalker()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
