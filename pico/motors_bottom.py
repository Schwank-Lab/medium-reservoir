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

pins = [(-1, -1, 4), # LB
        (-1, -1, 3), # Waste
        (-1, -1, 2), # Arabinose
        (-1, -1, 1), # Bleach
        (-1, -1, 0) # Water
        ]

modes = [ctl.MODE_ON, # LB
         ctl.MODE_ON, # Waste
         ctl.MODE_ON, # Arabinose
         ctl.MODE_DRAIN, # Bleach
         ctl.MODE_DRAIN # Water
         ] 

reservoires = [(None, None, Pin(m, Pin.OUT), mode)
            for ((_, _, m), mode) in zip(pins, modes)]

def test_motors():
    for s_low, s_high, m, mode in reservoires:
        m.value(1)

t_sec = utime.ticks_ms() / 1000
ctl.init(t_sec)

while True: 
    t_sec = utime.ticks_ms() / 1000
    ctl.update(reservoires, res_status_callback, t_sec)
    utime.sleep(0.5)





