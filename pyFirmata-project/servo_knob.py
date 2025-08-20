from pyfirmata import Arduino, SERVO, util
import time

# Define the board port. Change 'COM5' to your Arduino's port.
# On macOS/Linux, it might be '/dev/ttyACM0' or '/dev/tty.usbmodemXXXX'.
board = Arduino('COM5')

# Start an iterator to read from the board
it = util.Iterator(board)
it.start()

# Define the pins
pot_pin = board.get_pin('a:0:i')  # a: analog pin, 0: pin number, i: input
servo_pin = board.get_pin('d:9:s') # d: digital pin, 9: pin number, s: servo

# Attach the servo to the specified pin
board.digital[9].mode = SERVO

print("Board is connected. Move the potentiometer to control the servo.")

while True:
    try:
        # Read the analog value from the potentiometer (0.0 to 1.0)
        analog_value = pot_pin.read()

        # Check if the value is not None (i.e., we are receiving data)
        if analog_value is not None:
            # Map the analog value (0.0 - 1.0) to the servo angle (0 - 180)
            # The 'map' function in the provided code is not a standard Python function.
            # We'll do the mapping with simple multiplication.
            servo_angle = int(analog_value * 180)

            # Write the angle to the servo
            board.digital[9].write(servo_angle)
            
            print(f"Potentiometer Value: {round(analog_value, 2)} -> Servo Angle: {servo_angle}°")

    except AttributeError:
        # This can happen if the board is not ready to read the pin yet.
        pass
    
    # Wait for a short duration to avoid overloading the serial port
    time.sleep(0.05)