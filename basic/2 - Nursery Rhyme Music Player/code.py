
from adafruit_circuitplayground.express import cpx
import time

cpx.pixels.brightness = 0.3

notes = [
    392, 392, 392, 392, 440, 392, 330,
    392, 392, 392, 392, 440, 392, 330
]

colors = [
    (255, 20, 147),
    (0, 100, 255),
    (255, 255, 0)
]

while True:
    if cpx.button_a or cpx.button_b:
        print("BINGOOOOOOOOO  ( pelase catch the refference )!!! <3")

        for i in range(len(notes)):
            cpx.play_tone(notes[i], 0.3)
            cpx.pixels.fill(colors[i % 3])
            time.sleep(0.1)

        cpx.pixels.fill((0, 0, 0))
        print("Hope you enjoyed the song!")

        time.sleep(0.5)
