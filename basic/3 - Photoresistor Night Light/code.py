
from adafruit_circuitplayground.express import cpx
import time

cpx.pixels.brightness = 0.3

colors = [
    (255, 20, 147),
    (0, 100, 255),
    (255, 255, 0)
]

while True:
    light_level = cpx.light

    if light_level < 150:
        for i in range(10):
            cpx.pixels[i] = colors[i % 3]

    else:
        cpx.pixels.fill((0, 0, 0))
        print("<3")

    time.sleep(0.2)
