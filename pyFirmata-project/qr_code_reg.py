import cv2
from pyzbar.pyzbar import decode

# Open a video capture object for the default webcam
cap = cv2.VideoCapture(0)

print("QR Code Recognizer is running. Press 'q' to quit.")

while True:
    # Read a frame from the webcam
    ret, frame = cap.read()
    if not ret:
        break

    # Decode any QR codes in the frame
    decoded_objects = decode(frame)

    # Loop through all detected objects
    for obj in decoded_objects:
        # Print the decoded data
        decoded_data = obj.data.decode('utf-8')
        print("Data:", decoded_data)

        # Draw a bounding box around the QR code
        points = obj.polygon
        if len(points) == 4:
            x, y, w, h = obj.rect
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(frame, decoded_data, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

    # Display the resulting frame
    cv2.imshow('QR Code Reader', frame)

    # Exit on 'q' key press
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()