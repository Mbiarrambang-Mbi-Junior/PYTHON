import machine
import time
from vl53l0x import VL53L0X

# 1. Hardware Configuration
sda = machine.Pin(0)
scl = machine.Pin(1)
i2c = machine.I2C(0, sda=sda, scl=scl, freq=400000)

# Define Buzzer Pin (PWM for variable tone)
buzzer = machine.PWM(machine.Pin(15))
buzzer.duty_u16(0)  # Ensure it starts silent

# 2. Initialize ToF Sensor
tof = VL53L0X(i2c)

# Safety Threshold (in millimeters)
SAFE_ZONE_MM = 200 

def trigger_alarm(distance):
    """Immediate hardware response to collision risk."""
    print(f"COLLISION ALERT! Object at {distance}mm")
    buzzer.freq(1000)
    buzzer.duty_u16(32768) # 50% duty cycle
    time.sleep(0.1)
    buzzer.duty_u16(0)

# 3. Main Control Loop
print("Safety Bubble Active...")

while True:
    try:
        # Get precise distance measurement
        distance = tof.read()
        
        if distance < SAFE_ZONE_MM:
            trigger_alarm(distance)
        
        # Low latency polling
        time.sleep(0.05) 
        
    except Exception as e:
        print(f"Sensor Error: {e}")
        break