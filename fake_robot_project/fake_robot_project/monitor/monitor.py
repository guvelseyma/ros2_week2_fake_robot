#!/usr/bin/env/python3
import rclpy
from rclpy.node import Node
from my_interfaces.msg import RobotStatus

class MonitorNode(Node):

    def __init__(self):
        super().__init__("monitor")
        self.get_logger().info("Monitor has been started.")

        self.subscription = self.create_subscription(
            RobotStatus,
            '/robot_status',
            self.robot_status_callback,
            10
        )

        # RobotStatus türündeki mesajları /robot_status topic'inden dinlemek için abone oluşturuyoruz.
        # Mesaj geldiğinde robot_status_callback fonksiyonu çalışır.
        # 10 ise QoS mesaj kuyruğu derinliğidir.

    def robot_status_callback(self,msg):
        if msg.battery < 20.0:
            self.get_logger().warning(
                "Low battery warning: " + str(msg.battery)
            )

    #Batarya seviyesi %20'nin altına düştüğünde terminale düşük batarya uyarısı yazdırılır.

def main(args=None):
    rclpy.init(args = args)
    node = MonitorNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__name__':
    main()