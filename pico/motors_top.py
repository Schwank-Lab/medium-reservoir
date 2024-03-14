import utime
from machine import Pin

import medium_controller as ctl

def blink():
    led = Pin("LED", Pin.OUT)
    while True:
        led.on()
        utime.sleep(3)
        led.off()
        utime.sleep(3)

def res_status_callback(res_id, res_status):
    print('Reservoir', res_id, 'is', res_status)

def server_commands(msg): 
    print('Received message from server:', msg)

# sensor bottom, sensor top, motor id
pins = [(14, 15, 0), # LB 
        (12, 13, 3), # Bleach
        (10, 11, 2), # Water
        (8, 9, 4), # Waste
        (6, 7, 1) # Ara
        ] 

modes = [ctl.MODE_MED, # LB
         ctl.MODE_MED, # Bleach
         ctl.MODE_MED, # Water
         ctl.MODE_WASTE, # Waste
         ctl.MODE_MED # Ara
         ] 

reservoires = [(Pin(s_low, Pin.IN), Pin(s_high, Pin.IN), Pin(m, Pin.OUT), mode)
            for ((s_low, s_high, m), mode) in zip(pins, modes)]

def test_motors():
    for s_low, s_high, m, mode in reservoires:
        m.value(1)

while True: 
    t_sec = utime.ticks_ms() / 1000
    ctl.update(reservoires, res_status_callback, t_sec)
    utime.sleep(0.5)



