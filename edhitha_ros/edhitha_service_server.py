import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts


class EdhithaServiceServer(Node):

    def __init__(self):
        super().__init__('edhitha_service_server')

        self.srv = self.create_service(
            AddTwoInts,
            'edhitha_add_two_ints',
            self.add_callback
        )

        self.get_logger().info("Service server ready")

    def add_callback(self, request, response):

        response.sum = request.a + request.b

        self.get_logger().info(
            f"Incoming request: {request.a} + {request.b}"
        )

        return response


def main(args=None):

    rclpy.init(args=args)

    node = EdhithaServiceServer()

    rclpy.spin(node)

    rclpy.shutdown()


if __name__ == '__main__':
    main()
