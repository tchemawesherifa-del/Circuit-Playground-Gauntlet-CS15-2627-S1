
from adafruit_circuitplayground.express import cpx
import random
import time

cpx.pixels.brightness = 0.3

colors = [
    (255, 20, 147),
    (0, 100, 255),
    (255, 255, 0)
]

while True:
    if cpx.shake(shake_threshold=20):
        number = random.randint(1, 6)

        cpx.pixels.fill((0, 0, 0))

        for i in range(number):
            cpx.pixels[i] = colors[i % 3]

        print("Your dice roll ISSSSSS:", number, "! Good luck <3!")

        if number == 6:
            print("JACKPOT YAY!!!")
        elif number == 1:
            print("Better luck next time!")

        time.sleep(0.5)
