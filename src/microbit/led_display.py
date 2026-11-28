from microbit import *

# Independent LED matrix test
while True:
    for number in ("1", "2", "3"):
        display.show(number)
        sleep(1000)
