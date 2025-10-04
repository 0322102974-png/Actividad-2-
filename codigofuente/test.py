import qrcode
img = qrcode.make('HOLA')
type(img)  # qrcode.image.pil.PilImage
img.save("prueba.png")