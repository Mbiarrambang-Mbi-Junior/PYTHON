#How to initialize a camera connected to your pc for you openCV python projects
import cv2

# Initialize the camera.
# The argument '0' refers to the first camera connected to your system.
# If you have multiple cameras, you can change this number (e.g., 1, 2, etc.).
cam = cv2.VideoCapture(0)

# Check if the camera was opened successfully.
if not cam.isOpened():
    print("Error: Could not open video stream.")
    exit()

# Loop indefinitely to capture frames from the camera.
while True:
    # Read a frame from the camera.'ret' is a boolean value (True if frame is read correctly).
    # 'frame' is the actual frame (image) captured.
    ret, frame = cam.read()

    # If the frame was not read correctly, break the loop.
    if not ret:
        print("Error: Could not read frame.")
        break

    # Display the captured frame in a window.
    cv2.imshow('Live Camera Feed', frame)

    # Wait for a key press. The '27' is the ASCII code for the 'Esc' key.
    # The '1' indicates a 1-millisecond delay.
    if cv2.waitKey(1) == 27:
        break

# Release the camera and close all OpenCV windows.
cam.release()
cv2.destroyAllWindows()