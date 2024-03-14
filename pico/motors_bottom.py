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

pins = [(13, 14, 4), # Waste
        (-1, -1, 3), # Bleach
        (-1, -1, 2), # Water
        (-1, -1, 1), # Ara
        (-1, -1, 0) # LB
        ]

modes = [ctl.MODE_WASTE, # Waste
         ctl.MODE_DRAIN, # Bleach
         ctl.MODE_DRAIN, # Water
         ctl.MODE_ON, # Ara
         ctl.MODE_ON # LB
         ] 

reservoires = [(Pin(s_low, Pin.IN), Pin(s_high, Pin.IN), Pin(m, Pin.OUT), mode)
               if s_low != -1 and s_high != -1
               else (None, None, Pin(m, Pin.OUT), mode)
               for ((s_low, s_high, m), mode) in zip(pins, modes)]
               
def test_motors():
    for s_low, s_high, m, mode in reservoires:
        m.value(1)

t_sec = utime.ticks_ms() / 1000
ctl.init(t_sec)

while True: 
    t_sec = utime.ticks_ms() / 1000
    ctl.update(reservoires, res_status_callback, t_sec)
    utime.sleep(0.5)







