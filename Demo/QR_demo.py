import qrcode

data = "Name:Suyash, Emergency number:9044361714"   # Anything: text, URL, JSON, etc.

qr = qrcode.make(data)

qr.save("my_qr_code.png")

print("QR code generated successfully!")