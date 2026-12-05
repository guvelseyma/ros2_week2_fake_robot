#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_srvs.srv import Trigger

class ClientNode(Node):

    def __init__(self):
        super().__init__("client")
        self.get_logger().info("Client has been started.")


        self.client = self.create_client(  #Bir servis isteği gönderebilmemizi sağlayan istemci nesnesini oluşturur.
           Trigger,
           '/reset_battery'  #İstek göndereceğimiz servisin adı
        )

        #Burada yeni bir servis oluşturmadık.
        #Servisi fake_robot servis sunucusu oluşturuyor, biz sadece o servise bağlanmayı isteyebilecek bir CLient oluşturduk.

        while not self.client.wait_for_service(timeout_sec = 1.0):
            self.get_logger().info("Waiting for reset_battery service...")

        #'wait_for_service' = istemcinin bağlanmak istediği servisin ROS2 ağında kullanılabilir olup olmadığını kontrol eder.
        #'timeout_sec' = her kontrol denemesi için en fazla 1 saniye bekler.
        #'while not' = servis hazır değilse hazır olana kadar beklenir.Servis hazır olunca döngüden çıkılır.
        #Servis hazır olana kadar beklediğimize dair olan mesajımız devam eder.
        #fake_robot çalışmaya başlayınca bekleme sona erer.

        self.request = Trigger.Request() #Göndereceğimiz isteği hazırladık

        self.future = self.client.call_async(self.request) 
        self.future.add_done_callback(self.response_callback)  

        #future adında bir değişken oluşturuyoruz.
        #Bu değişkende servise gönderdiğimiz isteğin sonucunu takip etmemizi sağlayan nesneyi saklıyoruz.

        #'call_async' ile servis isteği oluşturuyoruz.
        #Servis isteğini gönderir ama cevabı beklerken programın çalışmasını durdurmaz.
        #İşlem tamamlana kadar takip edebileceğimiz bir 'future' nesnesi döndürür.

        #'add_done' işlem tamamlandığında callback fonksiyonunu çağırmamız için kullanılır.

    def response_callback(self, future):
        response = future.result()

        if response.success:
            self.get_logger().info(response.message)
        else:
            self.get_logger().error(response.message)

        #Servisten gelen cevabın başarılı olup olmadığını kontrol ediyoruz.


def main(args=None):
    rclpy.init(args = args)
    node = ClientNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__name__':
    main()

