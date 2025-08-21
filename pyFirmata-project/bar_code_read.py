import cv2
from pyzbar.pyzbar import decode

# Open a video capture object for the default webcam
cap = cv2.VideoCapture(0)

print("Barcode and QR Code Scanner is running. Press 'q' to quit.")

while True:
    # Read a frame from the webcam
    ret, frame = cap.read()
    if not ret:
        break

    # Decode any barcodes or QR codes in the frame
    decoded_objects = decode(frame)

    # Loop through all detected objects
    for obj in decoded_objects:
        # Print the type and data of the decoded object
        decoded_type = obj.type
        decoded_data = obj.data.decode('utf-8')
        print(f"Type: {decoded_type}, Data: {decoded_data}")

        # Draw a bounding box around the object
        points = obj.polygon
        if len(points) == 4:
            x, y, w, h = obj.rect
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(frame, decoded_data, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

    # Display the resulting frame
    cv2.imshow('Barcode and QR Code Scanner', frame)

    # Exit on 'q' key press
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()