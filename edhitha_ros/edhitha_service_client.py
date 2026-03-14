import sys
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts


class EdhithaServiceClient(Node):

    def __init__(self):
        super().__init__('edhitha_service_client')

        self.client = self.create_client(AddTwoInts, 'edhitha_add_two_ints')

        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('service not available, waiting...')

        self.req = AddTwoInts.Request()

    def send_request(self, a, b):

        self.req.a = a
        self.req.b = b

        future = self.client.call_async(self.req)

        rclpy.spin_until_future_complete(self, future)

        return future.result()


def main(args=None):

    rclpy.init(args=args)

    node = EdhithaServiceClient()

    a = int(sys.argv[1])
    b = int(sys.argv[2])

    response = node.send_request(a, b)

    node.get_logger().info(f"Result: {response.sum}")

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
