MODE_WASTE = 0
MODE_MED = 1
MODE_OFF = 2
MODE_ON = 3
MODE_DRAIN = 4 # periodically drains reservoire
DRAIN_INTERVAL_SEC = 60 * 60 # Every hour
DRAIN_DURATION_SEC = 20

start_time_sec = 0 # time point of the first reservoire drain

SENSOR_ON = 0
SENSOR_OFF = 1

MOTOR_ON = 1
MOTOR_OFF = 0

STATUS_OK = 0
STATUS_LOW = 1
STATUS_FULL = 2

def init(time_sec):
    """ Start time in seconds """
    global start_time_sec
    start_time_sec = time_sec
    
def update(reservoirs, callback, time_sec):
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
        elif mode == MODE_DRAIN:
            res_status, motor_val = drain_res(motor, time_sec)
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

def drain_res(motor, time_sec):
    should_drain = (time_sec - start_time_sec) % DRAIN_INTERVAL_SEC <= DRAIN_DURATION_SEC
    motor_status = MOTOR_ON if should_drain else MOTOR_OFF
    return STATUS_OK, motor_status


def stop_all(reservoirs):
    for _, _, m, _ in reservoirs:
        m.value(MOTOR_OFF)

def drain(reservoirs): 
    print('Draining reservoirs')
    


