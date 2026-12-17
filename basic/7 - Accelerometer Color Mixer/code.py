
from adafruit_circuitplayground.express import cpx
import time

cpx.pixels.brightness = 0.67

print("WELCOME TO MY COLOUR MIXER <3")

while True:
    x, y, z = cpx.acceleration

    red = int((x + 9.81) * 255 / 19.62)
    green = int((y + 9.81) * 255 / 19.62)
    blue = int((z + 9.81) * 255 / 19.62)

    red = max(0, min(255, red))
    green = max(0, min(255, green))
    blue = max(0, min(255, blue))

    cpx.pixels.fill((red, green, blue))

    time.sleep(0.1)
