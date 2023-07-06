from machine import Pin
from utime import sleep

# P_Sensorx: outputs 0 if liquid present, 1 if not present.
# Motor control: set P_Motorx high to activate, low to deactivate. e.g. P_Motor1.high()

P_Sensor1low = Pin(6, Pin.IN)
P_Sensor1upp = Pin(7, Pin.IN)
P_Motor1 = Pin(0, Pin.OUT)

P_Sensor2low = Pin(8, Pin.IN)
P_Sensor2upp = Pin(9, Pin.IN)
P_Motor2 = Pin(1, Pin.OUT)

P_Sensor3low = Pin(10, Pin.IN)
P_Sensor3upp = Pin(11, Pin.IN)
P_Motor3 = Pin(2, Pin.OUT)

P_Sensor4low = Pin(13, Pin.IN)
P_Sensor4upp = Pin(12, Pin.IN)
P_Motor4 = Pin(3, Pin.OUT)

P_Sensor5low = Pin(15, Pin.IN)
P_Sensor5upp = Pin(14, Pin.IN)
P_Motor5 = Pin(4, Pin.OUT)

# set all pin.outs low, just to be safe:
P_Motor1.low()
P_Motor2.low()
P_Motor3.low()
P_Motor4.low()
P_Motor5.low()

while True:
    print("read")
    print("Sensor1low", P_Sensor1low.value())
    print("Sensor1upp", P_Sensor1upp.value())
    sleep(2) 	