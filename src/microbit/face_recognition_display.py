from microbit import *

# UART receiver for K210
uart.init(baudrate=115200, bits=8, parity=None, stop=1,
          tx=pin1, rx=pin2)
buffer = ""
display.show(Image.HAPPY)
while True:
    if uart.any():
        data = uart.read()
        if data:
            for value in data:
                char = chr(value)
                if char == "$":
                    buffer = "$"
                elif char == "#":
                    if buffer == "$08Y00,":
                        display.show("1")
                    elif buffer == "$08Y01,":
                        display.show("2")
                    elif buffer == "$08Y02,":
                        display.show("3")
                    elif buffer == "$08N,":
                        display.show(Image.NO)
                    else:
                        display.clear()
                    buffer = ""
                elif buffer:
                    buffer += char
                    if len(buffer) > 32:
                        buffer = ""
    sleep(10)
