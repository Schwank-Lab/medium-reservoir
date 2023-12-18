MODE_WASTE = 0
MODE_MED = 1
MODE_OFF = 2
MODE_ON = 3

SENSOR_ON = 0
SENSOR_OFF = 1

MOTOR_ON = 1
MOTOR_OFF = 0

STATUS_OK = 0
STATUS_LOW = 1
STATUS_FULL = 2

def update(reservoirs, callback):
    """ Turns motors on/off depending liquid level. """
    for res_id, (sensor_low, sensor_high, motor, mode) in enumerate(reservoirs):
        motor_val = MOTOR_OFF 
        res_status = STATUS_OK
        if mode == MODE_ON:
            res_status, motor_val = STATUS_OK, MOTOR_ON
        elif mode == MODE_MED: 
            res_status, motor_val = update_medium(sensor_low, sensor_high, motor)
        elif mode == MODE_WASTE: 
            res_status, motor_val = update_waste(sensor_low, sensor_high, motor)
        else:
            continue
        if res_status != STATUS_OK:
            callback(res_id, res_status)
        motor.value(motor_val)

def update_medium(sensor_low, sensor_high, motor): 
    if sensor_high.value() == SENSOR_OFF:
        return STATUS_OK, MOTOR_ON
    elif sensor_low.value() == SENSOR_OFF:
        return STATUS_LOW, MOTOR_ON
    else:
        return STATUS_OK, MOTOR_OFF

def update_waste(sensor_low, sensor_high, motor): 
    if sensor_low.value() == SENSOR_ON:
        return STATUS_OK, MOTOR_ON
    elif sensor_high.value() == SENSOR_ON:
        return STATUS_FULL, MOTOR_ON
    else:
        return STATUS_OK, MOTOR_OFF

def stapp_all(reservoirs):
    for _, _, m, _ in reservoirs:
        m.value(MOTOR_OFF)

def drain(reservoirs): 
    print('Draining reservoirs')
    
