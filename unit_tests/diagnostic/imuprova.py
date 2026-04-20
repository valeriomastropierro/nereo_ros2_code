#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from diagnostic_msgs.msg import DiagnosticArray, DiagnosticStatus

class ImuDiagnosticPublisher(Node):
    def __init__(self):
        super().__init__('imu_diagnostic_pub')
        self.pub = self.create_publisher(DiagnosticArray, '/imu_diagnostic', 10)

        # Creo il messaggio
        msg = DiagnosticArray()
        status = DiagnosticStatus()
        status.level = DiagnosticStatus.OK  # 0
        status.name = "imu"
        status.message = "OK"
        status.hardware_id = "imu_1"
        status.values = []

        # Aggiungo lo status all'array
        msg.status.append(status)

        # Pubblico il messaggio
        self.pub.publish(msg)
        self.get_logger().info("Published DiagnosticArray with IMU OK status")

def main(args=None):
    rclpy.init(args=args)
    node = ImuDiagnosticPublisher()
    rclpy.spin_once(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
