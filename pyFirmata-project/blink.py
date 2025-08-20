from pyfirmata import Arduino
import time


board = Arduino("COM5")


#print(board.get_firmata_version())
loopTimes = input("How many times would you like the LED to Blink: ")
print("Blinking " + loopTimes + "times.")

for x in range(int(loopTimes)):
    board.digital[13].write(1)
    print("LED is ON")
    time.sleep(0.2)
    board.digital[13].write(0)
    print("LED is OFF")
    time.sleep(0.2)


#OR
#board = pyfirmata.Arduino('COM5')
#ledPin = board.get_pin('d:13:o')

#while True:
#    ledPin.write(1)
#    time.sleep(.5)
#    ledPin.write(0)
#    time.sleep(.5)