#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from my_interfaces.msg import RobotStatus
from my_interfaces.srv import SetSpeedLimit
from std_srvs.srv import Trigger # Bataryanın sıfırlanmasını istemek bir Service işlemidir.
                                 # Service bir node'un başka bir node'dan belirli bir işlemi gerçekleştirmesini istemesini sağlar. 
                                 # Bunun için ROS 2'nin hazır servis türlerinden Trigger'ı kullanıyoruz.

class FakeRobotNode(Node):

    def __init__(self):
        super().__init__("fake_robot")

        self.battery = 100.0 #bataryayı tanımladık
        self.speed = 0.0 #robotun başlangıç hız seviyesi
        self.speed_limit = 2.0 #izin verilen max hız limiti


        self.get_logger().info("Fake Robot has been started.")
        self.create_timer(1.0,self.timer_callback) 

        #timer_callback fonksiyonunun saniyede bir kez çalışması gerektiğini belirledik

        self.create_service(
            SetSpeedLimit,
            '/set_speed_limit',
            self.set_speed_limit_callback
            )
        
        #Hız limitini değiştirmek için SetSpeedLimit service kullanacağımızı belirttik

        self.create_service(
            Trigger,
            '/reset_battery',
            self.reset_battery_callback
            )

        #SetSpeed limit servisinin request ve response yapısını kullanmak için gerekli.
        

        self.publisher_ = self.create_publisher(
            RobotStatus,
            '/robot_status',
            10
        )

        #RobotStatus mesajlarını /robot_status topic'ine yayınlamak için publisher oluşturduk.


    def timer_callback(self):
        self.battery = max(0.0,self.battery - 1)

        #Bataryanın min seviyesini 0.0 olacak şekilde tuttuk böylece eksiye düşmeyecek. 
        #Ayrıca her saniye birer birer azalacak.

        msg = RobotStatus()
        msg.name = "Fake Robot"
        msg.battery = self.battery
        msg.speed = self.speed
        msg.emergency_stop = False
        msg.stamp = self.get_clock().now().to_msg()

        self.publisher_.publish(msg)

        self.get_logger().info("Battery:"+str(self.battery))

        #RobotStatus mesajının alanlarını doldurduk.
        
    def set_speed_limit_callback(self,request,response):
        if 0.0 <= request.limit <= 2.0:
            self.speed_limit = request.limit
            response.success = True
            response.message = ("Speed limit accepted.")

        else:
            response.success = False
            response.message = ("Invalid speed limit! Maximum limit is 2.0 m/s!")

        return response

    #Hız limitinin 0.0 ile 2.0 değerleri arasında olup olmadığını kontrol ettik.
    #Geçerli bir hız limitiyse kabul ediyor değilse hata mesajı döndürüyoruz.

    def reset_battery_callback(self,request,response):
        self.battery = 100.0
        response.success = True
        response.message = "Battery reset to 100%"

        return response

    #Reset Battery servisi çağrıldığında bataryayı %100'e döndürüyoruz.

def main(args=None):
    rclpy.init(args = args)
    node = FakeRobotNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__  == '__name__':
    main()