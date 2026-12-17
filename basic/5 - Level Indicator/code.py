
from adafruit_circuitplayground.express import cpx
import time

cpx.pixels.brightness = 0.67

pink = (255, 20, 147)
green = (0, 255, 0)

while True:
    x, y, z = cpx.acceleration

    cpx.pixels.fill((0, 0, 0))

    if -1 <= x <= 1 and -1 <= y <= 1:
        cpx.pixels.fill(green)
        cpx.stop_tone()

    else:
        if x > 1:
            for i in range(5, 10):
                cpx.pixels[i] = pink

        if x < -1:
            for i in range(0, 5):
                cpx.pixels[i] = pink

        if y > 1:
            for i in [0, 1, 2, 7, 8, 9]:
                cpx.pixels[i] = pink

        if y < -1:
            for i in range(2, 8):
                cpx.pixels[i] = pink

        cpx.start_tone(440)

    time.sleep(0.1)
