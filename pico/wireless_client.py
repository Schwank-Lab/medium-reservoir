import network
import usocket

from time import sleep

from config import PORT 

ssid = 'radyga'
password = 'undertherainbow'

def wifi_connect():
    #Connect to WLAN
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    wlan.connect(ssid, password)
    while wlan.isconnected() == False:
        print('Waiting for connection...')
        sleep(1)
    gateway_ip = wlan.ifconfig()[2]
    print(wlan.ifconfig())
    return wlan, gateway_ip

def server_connect(ip):
    sock = usocket.socket()
    sock.connect((ip, PORT))
    print('Connected to server')
    sock.setblocking(False)
    return sock

def server_reconnect(wlan, gateaway_ip):
    if not wlan.isconnected():
        wlan, gateaway_ip = wifi_connect()
    sock = server_connect(gateaway_ip)
    return sock

def receive_commands(sock, callback):
    """ Returns False if connection is lost."""
    try:
        msg = sock.recv(1024)
        if len(msg) == 0: 
            return True
        try:  
            callback(msg)
        except Exception as ex:
            print('Error while executing callback', ex)
        finally:
            return True
    except ex:
        print('Error while receiving command from server', ex)
        sock.close()
        return False

def server_disconnect(sock):
    sock.close()

