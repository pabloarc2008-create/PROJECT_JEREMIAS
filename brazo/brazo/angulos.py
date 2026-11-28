import rclpy
from std_msgs.msg import Float64
from std_msgs.msg import String
from geometry_msgs.msg import Twist
from geometry_msgs.msg import Vector3
from std_msgs.msg import Int32
import time

msg3 = Twist()
opti = Int32()
pub = None
msg = Float64()
msg1 = Float64()
msg2 = Float64()
angulos = Vector3()

tecla = ''


def main():
    global pub, msg, msg1, msg2

    rclpy.init()
    node = rclpy.create_node('angulo')

    pub = node.create_publisher(Vector3, 'angles', 10)
  
    sub = node.create_subscription(String, 'tecla', callback, 10)
    sub1 = node.create_subscription(Int32, 'coso', callback1, 10)
    angulos.x = 90.0
    angulos.y = 90.0
    angulos.z = 90.0

    while rclpy.ok():
        rclpy.spin_once(node, timeout_sec=0.1)
        jeremias()
        anglepub()
        
   
        pub.publish(angulos)
     
        
        node.get_logger().info(f'Published1: "{angulos.x}"')
        node.get_logger().info(f'Published2: "{angulos.y}"')
        node.get_logger().info(f'Published3: "{angulos.z}"')

        time.sleep(0.5) 
 
    node.destroy_node()
    rclpy.shutdown()


def anglepub():
    global pub, msg, msg1, msg2, tecla

    if tecla == 'w':
        angulos.x = angulos.x + 10
        if angulos.x > 180:
            angulos.x = 180

    
    if tecla == 's':
        angulos.x = angulos.x - 10
        if angulos.x < 0:
            angulos.x = 0
        

   
    if tecla == 'a':
        angulos.y = angulos.y - 10
        if angulos.y < 0:
            angulos.y = 0
       

    
    if tecla == 'd':
        angulos.z = angulos.z - 10
        if angulos.z < 0:
            angulos.z = 0
      

   
    if tecla == 'q':
        angulos.y = angulos.y + 10
        if angulos.y > 180:
            angulos.y = 180
    

   
    if tecla == 'e':
        angulos.z = angulos.z + 10
      
        if angulos.z > 180:
            angulos.z = 180

    tecla = ''


def callback(stmsg):
    global tecla

    tecla = stmsg.data
    print(f"Received tecla: {tecla}")

def callback1(stdmsg):
    global opti

    if stdmsg.data == 1:
        opti = 1

    if stdmsg.data == 2:
        opti = 2

    if stdmsg.data == 3:
        opti = 3


def jeremias():

    global pub, msg, msg1, msg2
    angulos = Vector3()
    angulos.x = msg.data
    angulos.y = msg1.data
    angulos.z = msg2.data
    return angulos




if __name__ == '__main__':
    main()