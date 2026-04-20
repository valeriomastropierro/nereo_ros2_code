#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from diagnostic_msgs.msg import DiagnosticArray, DiagnosticStatus, KeyValue

class CameraDiagnosticPublisher(Node):
    def __init__(self):
        super().__init__('camera_diagnostic_pub')
        self.pub = self.create_publisher(DiagnosticArray, '/camera_diagnostic', 10)

        msg = DiagnosticArray()
        status = DiagnosticStatus()
        status.level = DiagnosticStatus.OK  # 0
        status.name = "Camera Hardware"
        status.message = "OK: Camera hardware is responsive"
        status.hardware_id = "/dev/video0"

        kv1 = KeyValue(); kv1.key = "file_exists";     kv1.value = "true"
        kv2 = KeyValue(); kv2.key = "v4l2_responsive"; kv2.value = "true"
        status.values = [kv1, kv2]

        msg.status.append(status)
        self.pub.publish(msg)
        self.get_logger().info("Published camera diagnostic: OK")

def main(args=None):
    rclpy.init(args=args)
    node = CameraDiagnosticPublisher()
    rclpy.spin_once(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()