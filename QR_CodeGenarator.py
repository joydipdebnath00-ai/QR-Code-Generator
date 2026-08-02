import qrcode

# Take input for creating qr 
text = input("Enter Text or URL : ")

# Use the make function to create
qr = qrcode.make(text)

# Save the qr in this file
filename = "qrcode.png"

# Save by this function
qr.save(filename)

print("QR saves as", filename)
