import rclpy
from std_msgs.msg import String, Int32
import time

opt = 0


def callback(stdmsg):
    global opt
    opt = stdmsg.data
    print(f"Received option: {opt}")


def main():
    global opt

    rclpy.init()

    node = rclpy.create_node('teclas')

    pub = node.create_publisher(String, 'tecla', 10)
    sub = node.create_subscription(Int32, 'coso', callback, 10)

    try:
        while rclpy.ok():

            rclpy.spin_once(node, timeout_sec=0.1)

            if opt == 1:
                stmsg = String()
                stmsg.data = input("Ingrese una tecla: ")
                pub.publish(stmsg)

                node.get_logger().info(f'Published: "{stmsg.data}"')

                

            elif opt == 2:
                stmsg = String()
                stmsg.data = 'x'
                pub.publish(stmsg)

                node.get_logger().info(f'Published: "{stmsg.data}"')

                

            elif opt == 3:
                stmsg = String()
                stmsg.data = 'p'
                pub.publish(stmsg)

                node.get_logger().info(f'Published: "{stmsg.data}"')

               

    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()