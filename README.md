# PROJECT_JEREMIAS
Wonderful project learning ROS2 with RAS Javeriana
 
## Description
This proyects it's about Robotic Arm (Jeremias), it can draw in a paper 
sheet using a pencil or something similar, Jeremias uses 3 servomotors 
in three diferent articulations to control his pencil's position. You 
can control it manually using your keyboard (W-S, servo1; Q-A,sevo2; E-
D,servo3), or you can use an automatic preset to draw a triangle and a 
square.

## Hardware requeriments
- ESP32 WROOM-32
- 3 Servomotors SG90
- A 5V Power supply or three 3.7V lithium batteries 4800mAH
- **NOTE:** You'll need to use a DC-DC regulator if you use the bateteries.

## Software prerequisitesh
- Visual Code compatible
- ROS2
- PlatformIO

## Setup
1. Create a workspace folder on your computer's root.
2. Clone or download the repository on that folder, make sure to unzip if it's nesessary.
3. Rename the folder "PROJECT_JEREMIAS" to "src".
4. Open your terminal and type 'colcon build' **in your workspace folder, NOT in the src**.
5. Open visual code on the workspace folder to have access to the nodes.
6. **In a new window**, use the PlatformIO core open the firmware folder.
7. Upload the firwrae writting 'pio run --taget upload'.
8. Also you need to change the serial port in the node serial_bridge.py.
