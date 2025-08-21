# QR code generator with python
import qrcode

# The data you want to encode in the QR code
data = "https://www.google.com"

# Create a QR code instance
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,
    border=4,
)

# Add data to the instance
qr.add_data(data)
qr.make(fit=True)

# Create an image from the QR Code instance
img = qr.make_image(fill_color="black", back_color="white")

# Save the image file
img.save("my_qrcode.png")

print("QR code generated and saved as my_qrcode.png")