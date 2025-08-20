import cv2 as cv

# Read images

#img = cv.imread('Photos/sword.jpeg')

#cv.imshow('Sword', img)

# Reading videos

capture = cv.VideoCapture('Videos/Smart Attendance Management System (SAMS) with RFID - Google Slides - Google Chrome 2025-06-24 12-41-27.mp4')

while True:
    isTrue, frame = capture.read()

    cv.imshow('Video', frame)

    if cv.waitKey(20) & 0xFF==ord('d'):
        break

capture.release()
cv.destroyAllWindows()