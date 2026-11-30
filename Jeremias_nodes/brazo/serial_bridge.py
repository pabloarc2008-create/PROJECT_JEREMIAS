import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Vector3
import serial

node = None
arduino = None

var = Vector3()


def set_arduino_conf(node: Node):

    host = node.get_parameter('host').value
    baud_rate = node.get_parameter('baud_rate').value

    return serial.Serial(host, baud_rate, timeout=0.1)


def msg_callback(angulos: Vector3):

    global node, arduino

    x = angulos.x
    y = angulos.y
    z = angulos.z

    # Construir el vector
    mensaje = f'{x},{y},{z}\n'

    # Enviar al ESP32
    arduino.write(mensaje.encode('utf-8'))

    node.get_logger().info(f'Mensaje enviado: {mensaje.strip()}')

    var.x = angulos.x
    var.y = angulos.y
    var.z = angulos.z

    


def main():

    global node, arduino

    rclpy.init()

    node = rclpy.create_node('serial_bridge')

    # //serial_port to change//
    node.declare_parameter('host', '/dev/ttyUSB0') 
    node.declare_parameter('baud_rate', 115200)

    arduino = set_arduino_conf(node)

    sub = node.create_subscription(
        Vector3,
        '/angles',
        msg_callback,
        10
    )

    node.get_logger().info('Puente serial iniciado')

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:  
        pass

    finally:
        arduino.close()
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()