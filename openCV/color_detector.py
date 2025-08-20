#How to detect colors using python laidry openCV(eg.green colors)
#to turn on an LED on an arduino board(any board works)
import cv2
import numpy as np
import serial
import time

#change the COM5 port to mach yours
arduino = serial.Serial(port='COM5', baudrate=115200, timeout=.1)

def write_to_arduino(x):
    arduino.write(bytes(x, 'utf-8'))
    time.sleep(0.05)

cam = cv2.VideoCapture(0)

while True:
    ret, frame = cam.read()
    if not ret:
        break

    # Convert the frame from BGR to HSV color space
    hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Define the color you want to detect (e.g., Green)
    # Hue, Saturation, Value
    lower_green = np.array([35, 100, 100])
    upper_green = np.array([85, 255, 255])

    # Create a mask for the green color
    mask = cv2.inRange(hsv_frame, lower_green, upper_green)

    # Count the number of pixels in the mask
    pixel_count = cv2.countNonZero(mask)

    # If the number of green pixels is above a threshold, turn the LED on
    if pixel_count > 100:
        print("Green color detected - Turning LED ON")
        write_to_arduino('1')
    else:
        print("No green color detected - Turning LED OFF")
        write_to_arduino('0')

    # Display the original frame and the mask
    cv2.imshow('Original Frame', frame)
    cv2.imshow('Mask', mask)

    # Exit on 'q' key press
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()
arduino.close()