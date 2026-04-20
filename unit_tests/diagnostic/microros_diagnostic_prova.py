#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from diagnostic_msgs.msg import DiagnosticArray, DiagnosticStatus
from rclpy.qos import qos_profile_sensor_data

class MicroRosDiagnosticPublisher(Node):
    def __init__(self):
        super().__init__('microros_diagnostic_pub')
        
        # NOTA BENE: Il topic deve essere esattamente '/diagnostic_messages'
        # e usiamo qos_profile_sensor_data per compatibilità con la GUI
        self.pub = self.create_publisher(DiagnosticArray, '/diagnostic_messages', qos_profile_sensor_data)

        msg = DiagnosticArray()
        status = DiagnosticStatus()
        
        status.level = DiagnosticStatus.OK  # Metti a 2 (DiagnosticStatus.ERROR) per testare l'errore!
        status.name = "Diagnostic MicroROS"
        status.message = "OK: Collegamento con STM32 stabile"
        status.hardware_id = "stm32_flight_controller"
        status.values = []

        msg.status.append(status)

        self.pub.publish(msg)
        self.get_logger().info("Published Micro-ROS diagnostic: OK")

def main(args=None):
    rclpy.init(args=args)
    node = MicroRosDiagnosticPublisher()
    rclpy.spin_once(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()