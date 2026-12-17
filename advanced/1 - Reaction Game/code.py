
from adafruit_circuitplayground.express import cpx
import time
import random

cpx.pixels.brightness = 0.67

red = (255, 0, 0)
blue = (0, 0, 255)
white = (255, 255, 255)

print("WELCOME TO THE REACTION GAME <3")

while True:

    for i in range(5):
        cpx.pixels[i] = red

    for i in range(5, 10):
        cpx.pixels[i] = blue

    print("RED = BUTTON A")
    print("BLUE = BUTTON B")
    print("WAIT FOR WHITE!!!")

    wait_time = random.uniform(2, 5)
    start_time = time.monotonic()

    winner = None

    while time.monotonic() - start_time < wait_time:

        if cpx.button_a:
            winner = blue
            print("RED PRESSED TOO EARLY! BLUE WINS!!!!!!!!!!!!!!!!!!!!")
            break

        if cpx.button_b:
            winner = red
            print("BLUE PRESSED TOO EARLY! RED WINS!")
            break

    if winner is None:

        cpx.pixels.fill(white)
        print("GO GO GO!!! >; ")

        while not cpx.button_a and not cpx.button_b:
            pass

        if cpx.button_a:
            winner = red
            print("RED WINS YAYAYA goodjon!!!")

        else:
            winner = blue
            print("BLUE WINS YAYYAY !!!")

    cpx.pixels.fill(winner)
    cpx.play_tone(440, 0.5)

    time.sleep(2)

    while cpx.button_a or cpx.button_b:
        pass

    time.sleep(0.5)
