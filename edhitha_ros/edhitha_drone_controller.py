import rclpy
from rclpy.node import Node

from geometry_msgs.msg import Twist
from mavros_msgs.srv import CommandBool
from mavros_msgs.srv import SetMode


class EdhithaDroneController(Node):

    def __init__(self):
        super().__init__('edhitha_drone_controller')

        self.vel_pub = self.create_publisher(
            Twist,
            '/mavros/setpoint_velocity/cmd_vel',
            10
        )

        self.arm_client = self.create_client(
            CommandBool,
            '/mavros/cmd/arming'
        )

        self.mode_client = self.create_client(
            SetMode,
            '/mavros/set_mode'
        )

        self.timer = self.create_timer(1.0, self.control_loop)

        self.step = 0


    def control_loop(self):

        if self.step == 0:

            self.get_logger().info("Setting GUIDED mode")

            req = SetMode.Request()
            req.custom_mode = "GUIDED"

            self.mode_client.call_async(req)

            self.step += 1


        elif self.step == 1:

            self.get_logger().info("Arming drone")

            req = CommandBool.Request()
            req.value = True

            self.arm_client.call_async(req)

            self.step += 1


        elif self.step == 2:

            self.get_logger().info("Moving drone forward")

            msg = Twist()
            msg.linear.x = 1.0

            self.vel_pub.publish(msg)


def main(args=None):

    rclpy.init(args=args)

    node = EdhithaDroneController()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()
