#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.msg import Int64
 
 
class NumberCounter(Node):
    def __init__(self):
        super().__init__("number_counter")
        self.soma_numeros_recebidos = 0
        self.subscriber_ = self.create_subscription(Int64,"numbers", self.callback_number, 10)
        self.publisher_ = self.create_publisher(Int64, "number_counter", 10)
        self.get_logger().info("Number Counter foi inicializado")

    def callback_number(self, numbers: Int64):
        numero_recebido = numbers.data
        self.soma_numeros_recebidos += numero_recebido

        contador_numeros = Int64()
        contador_numeros.data = self.soma_numeros_recebidos 
        self.publisher_.publish(contador_numeros)

        
 
def main(args=None):
	rclpy.init(args=args)
	node = NumberCounter()
	rclpy.spin(node) 
	rclpy.shutdown()
 
 
if __name__ == "__main__":
	main()