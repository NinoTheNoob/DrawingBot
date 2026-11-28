# Discord Whiteboard Auto-Drawer
A Python automation script using OpenCV and PyAutoGUI to trace line-art images stroke-by-stroke onto Discord's native Whiteboard (Jamspace) activity.

## Important Notice on Image Types:
This script is built specifically for high-contrast black-and-white line art or coloring pages (like clean sketches). If you try to use standard color photographs, gradients, or filled images, the edge detection will pick up random shadows, borders, or shading textures and ruin the drawing!

## Requirements & Setup
Python 3.x installed on your system.

Install the required libraries via terminal:

Bash
'''
pip install pyautogui opencv-python numpy keyboard
'''
Place your target image in the same folder and name it monalisa.jpg.
