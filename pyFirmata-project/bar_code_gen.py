from barcode import Code128
from barcode.writer import ImageWriter

# The data you want to encode.
# For Code 128, this can be letters, numbers, and some symbols.
data = '1234567890'

# Create the barcode object
code = Code128(data, writer=ImageWriter())

# Save the barcode as a PNG file.
# The filename will be '1234567890.png'
filename = code.save(data)

print(f"Barcode generated and saved as {filename}")