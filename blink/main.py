import utime
from machine import Pin

def blink():
    led = Pin("LED", Pin.OUT)
    pin0 = Pin(0, Pin.OUT)
    pin1 = Pin(1, Pin.OUT)
    while True:
        led.on()
        pin0.on()
        pin1.on()
        utime.sleep(3)
        led.off()
        pin0.off()
        pin1.off()
        utime.sleep(3)

blink()
