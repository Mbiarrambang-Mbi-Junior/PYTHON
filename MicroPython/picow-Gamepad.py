import bluetooth
import asyncio
import aioble
from machine import Pin, ADC

# --- Device Configuration ---
DEVICE_NAME = "PicoW_Gamepad"
APPEARANCE_GAMEPAD = 0x03C4  # Gamepad appearance code

BUTTON_PINS = [12, 14, 22, 26] # GPIOs
VRX_PIN = 28 # ADC2 (Pico ADC pins are 26, 27, 28)
VRY_PIN = 27 # ADC1

# Setup Hardware
buttons = [Pin(pin, Pin.IN, Pin.PULL_UP) for pin in BUTTON_PINS]
vrx_adc = ADC(Pin(VRX_PIN))
vry_adc = ADC(Pin(VRY_PIN))

# --- HID Service Setup ---
HID_SERVICE_UUID = bluetooth.UUID(0x1812)
HID_REPORT_UUID = bluetooth.UUID(0x2A4D)
HID_REPORT_MAP_UUID = bluetooth.UUID(0x2A4B)

# The "Language" the gamepad speaks (HID Report Descriptor)
HID_REPORT_DESC = bytes([
    0x05, 0x01, 0x09, 0x05, 0xA1, 0x01, 0x85, 0x01,
    0x05, 0x09, 0x19, 0x01, 0x29, 0x08, 0x15, 0x00,
    0x25, 0x01, 0x95, 0x08, 0x75, 0x01, 0x81, 0x02,
    0x05, 0x01, 0x09, 0x30, 0x09, 0x31, 0x15, 0x00,
    0x26, 0xFF, 0x00, 0x75, 0x08, 0x95, 0x02, 0x81, 0x02,
    0xC0
])

# Register BLE Services
hid_service = aioble.Service(HID_SERVICE_UUID)
h_rep_map = aioble.Characteristic(hid_service, HID_REPORT_MAP_UUID, read=True)
h_rep = aioble.Characteristic(hid_service, HID_REPORT_UUID, read=True, notify=True)
h_rep_map.write(HID_REPORT_DESC)

def get_report():
    # Read Joysticks (0-65535 to 0-255)
    x = vrx_adc.read_u16() >> 8
    y = vry_adc.read_u16() >> 8
    
    # Read Buttons (Bitmask)
    btn_mask = 0
    for i, btn in enumerate(buttons):
        if not btn.value():
            btn_mask |= (1 << i)
            
    # Format: [Buttons, X-Axis, Y-Axis]
    return struct.pack("<BBB", btn_mask, x, y)

async def peripheral_task():
    while True:
        print("Advertising...")
        async with await aioble.advertise(
            250_000,
            name=DEVICE_NAME,
            appearance=APPEARANCE_GAMEPAD,
            services=[HID_SERVICE_UUID],
        ) as connection:
            print("Connected to", connection.device)
            while connection.is_connected():
                # Read hardware and send update
                report = bytes([0] * 1) # Placeholder for report logic
                # For real use, you'd use a more robust HID library 
                # but here is the manual loop:
                btn_mask = 0
                for i, btn in enumerate(buttons):
                    if not btn.value(): btn_mask |= (1 << i)
                
                x = vrx_adc.read_u16() >> 8
                y = vry_adc.read_u16() >> 8
                
                # Send data to host
                h_rep.notify(connection, bytes([btn_mask, x, y]))
                await asyncio.sleep_ms(10)
            print("Disconnected")

async def main():
    await peripheral_task()

import struct
asyncio.run(main())