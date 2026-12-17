
from adafruit_circuitplayground.express import cpx
import time

cpx.pixels.brightness = 0.3

pink = (255, 20, 147)
blue = (0, 100, 255)
yellow = (255, 255, 0)

A1_on = False
A2_on = False
A3_on = False
A4_on = False
A5_on = False
A6_on = False
A7_on = False

old_A1 = False
old_A2 = False
old_A3 = False
old_A4 = False
old_A5 = False
old_A6 = False
old_A7 = False

while True:

    if cpx.touch_A1 and not old_A1:
        A1_on = not A1_on
        cpx.pixels[5] = pink if A1_on else (0, 0, 0)
        cpx.pixels[6] = pink if A1_on else (0, 0, 0)

    if cpx.touch_A2 and not old_A2:
        A2_on = not A2_on
        cpx.pixels[7] = blue if A2_on else (0, 0, 0)
        cpx.pixels[8] = blue if A2_on else (0, 0, 0)

    if cpx.touch_A3 and not old_A3:
        A3_on = not A3_on
        cpx.pixels[9] = yellow if A3_on else (0, 0, 0)

    if cpx.touch_A4 and not old_A4:
        A4_on = not A4_on
        cpx.pixels[0] = pink if A4_on else (0, 0, 0)

    if cpx.touch_A5 and not old_A5:
        A5_on = not A5_on
        cpx.pixels[1] = blue if A5_on else (0, 0, 0)
        cpx.pixels[2] = blue if A5_on else (0, 0, 0)

    if cpx.touch_A6 and not old_A6:
        A6_on = not A6_on
        cpx.pixels[3] = yellow if A6_on else (0, 0, 0)

    if cpx.touch_A7 and not old_A7:
        A7_on = not A7_on
        cpx.pixels[4] = pink if A7_on else (0, 0, 0)

    old_A1 = cpx.touch_A1
    old_A2 = cpx.touch_A2
    old_A3 = cpx.touch_A3
    old_A4 = cpx.touch_A4
    old_A5 = cpx.touch_A5
    old_A6 = cpx.touch_A6
    old_A7 = cpx.touch_A7

    time.sleep(0.05)
