#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from diagnostic_msgs.msg import DiagnosticArray, DiagnosticStatus

class ThrusterDiagnosticPublisher(Node):
    def __init__(self):
        super().__init__('thruster_diagnostic_pub')
        # Assicurati che il topic corrisponda a quello che hai messo nella GUI (con o senza slash)
        self.pub = self.create_publisher(DiagnosticArray, '/thruster_diagnostic', 10)

        # Creo il messaggio
        msg = DiagnosticArray()
        status = DiagnosticStatus()
        
        status.level = DiagnosticStatus.OK  # 0 (Per testare l'errore, cambialo in DiagnosticStatus.ERROR che equivale a 2)
        status.name = "thrusters"
        status.message = "OK"
        status.hardware_id = "thrusters_controller"
        status.values = []

        # Aggiungo lo status all'array
        msg.status.append(status)

        # Pubblico il messaggio
        self.pub.publish(msg)
        self.get_logger().info("Published DiagnosticArray with Thruster OK status")

def main(args=None):
    rclpy.init(args=args)
    node = ThrusterDiagnosticPublisher()
    rclpy.spin_once(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()