import rclpy
from std_msgs.msg import String
from std_msgs.msg import Int32
import time

stdmsg = Int32()

def main():
    rclpy.init()
    node = rclpy.create_node('menu')
    pub = node.create_publisher(Int32, 'coso', 10)

    print("Menu de opciones:")
    print("1. control por teclado")
    print("2. cuadrado")
    print("3. triangulo")

    stdmsg.data = int(input("Ingrese una tecla: "))
    pub.publish(stdmsg)
    node.get_logger().info(f'Published: "{stdmsg.data}"')
    time.sleep(0.5)

    
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()