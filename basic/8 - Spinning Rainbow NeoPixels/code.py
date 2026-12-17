
from adafruit_circuitplayground.express import cpx
import time

cpx.pixels.brightness = 0.67

print("WELCOME TO MY RAINBOWWWWW YAYAYAY <3")

colors = [
    (255, 0, 0),
    (255, 127, 0),
    (255, 255, 0),
    (0, 255, 0),
    (0, 255, 255),
    (0, 0, 255),
    (128, 0, 255),
    (255, 0, 255),
    (255, 20, 147),
    (255, 255, 255)
]

while True:

    for i in range(10):
        cpx.pixels[i] = colors[i]

    if cpx.switch:
        colors.insert(0, colors.pop())
    else:
        colors.append(colors.pop(0))

    time.sleep(0.25)
