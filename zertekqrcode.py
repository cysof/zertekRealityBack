import qrcode
from PIL import Image

# Generate QR code
qr = qrcode.QRCode(
    version=1,  # Controls size (1 is smallest, 40 is largest)
    error_correction=qrcode.constants.ERROR_CORRECT_L,  # L, M, Q, H
    box_size=10,  # Size of each box in pixels
    border=4,  # Border thickness in boxes
)
qr.add_data('https://zertekrealtyhome.online')
qr.make(fit=True)

# Create the image
img = qr.make_image(fill_color="black", back_color="white")

# Save it
img.save("zertek_qr.png")
print("✅ QR code generated: zertek_qr.png")