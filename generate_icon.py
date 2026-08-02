from PIL import Image, ImageDraw, ImageFont

# Create a simple icon with a colored circle and letter 'A'
size = (256, 256)
img = Image.new('RGBA', size, (0, 0, 0, 0))
d = ImageDraw.Draw(img)
# circle
d.ellipse((16, 16, 240, 240), fill=(56,189,248,255))
# letter
try:
    font = ImageFont.truetype('arial.ttf', 140)
except Exception:
    font = ImageFont.load_default()
text = 'A'
try:
    w, h = font.getsize(text)
except Exception:
    try:
        bbox = d.textbbox((0,0), text, font=font)
        w = bbox[2]-bbox[0]
        h = bbox[3]-bbox[1]
    except Exception:
        w, h = (100, 100)
d.text(((size[0]-w)/2, (size[1]-h)/2-10), text, font=font, fill=(255,255,255,255))
# save as ico
img.save('agenda.ico', format='ICO', sizes=[(256,256),(128,128),(64,64),(48,48),(32,32),(16,16)])
print('agenda.ico criado')
