import utime
from machine import Pin
from wireless_client import Client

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

pins = [(6, 7, 0), (8, 9, 1), (10, 11, 2), (13, 12, 3), (15, 14, 4)]

modes = [ctl.MODE_MED, ctl.MODE_WASTE, ctl.MODE_MED, ctl.MODE_OFF, ctl.MODE_ON]

reservoires = [(Pin(s_low, Pin.IN), Pin(s_high, Pin.IN), Pin(m, Pin.OUT), mode)
            for ((s_low, s_high, m), mode) in zip(pins, modes)]

# blink()

def test_motors():
    for s_low, s_high, m, mode in reservoires:
        m.value(1)

# while True:
#    test_motors()
#     utime.sleep(3)

# client = Client(callback=server_commands)
while True:
    t_sec = utime.ticks_ms() / 1000
    ctl.update(reservoires, res_status_callback, t_sec)
    utime.sleep(0.5)
    # client.cycle()
#     server_connected = receive_commands(conn, server_commands)
#     if not server_connected:
#        conn = server_reconnect(wlan, gateaway_ip) 


