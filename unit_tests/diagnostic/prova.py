#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from diagnostic_msgs.msg import DiagnosticArray, DiagnosticStatus

class BarometerDiagnosticPublisher(Node):
    def __init__(self):
        super().__init__('barometer_diagnostic_pub')
        self.pub = self.create_publisher(DiagnosticArray, '/barometer_diagnostic', 10)
        msg = DiagnosticArray()
        status = DiagnosticStatus()
        status.level = DiagnosticStatus.OK  # 0
        status.name = "barometer"
        status.message = "OK"
        status.hardware_id = "barometer_1"
        status.values = []
        msg.status.append(status)
        self.pub.publish(msg)
        self.get_logger().info("Published DiagnosticArray with OK status")

def main(args=None):
    rclpy.init(args=args)
    node = BarometerDiagnosticPublisher()
    rclpy.spin_once(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
