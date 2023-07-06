import socket

def listen(ip):
    s = socket.socket()
    s.connect((ip, 8080))
    print(s.recv(1024))
    s.close()

listen('10.42.0.1')
