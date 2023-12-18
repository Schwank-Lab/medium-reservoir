import socket
import threading
import logging
import time 

from pico.config import PORT

logger = logging.getLogger('spCas9ps')

class ResServer:

    def __init__(self, port=PORT):
        self._sock = socket.socket()
        self._sock.bind(('0.0.0.0', port))
        self._sock.listen()
        self._conn = None


    def connect(self, asynch=False):
        if asynch:
            self._thread = threading.Thread(target=self._connect)
            self._thread.start()
        else:
            self._connect()

    def _connect(self):
        logger.info('ResServer: listening for incoming connection.')
       	self._conn, (addr, port) = self._sock.accept()
        logger.info(f'ResServer: Got connection from {addr}:{port}')


    def is_connected(self):
        return self._conn is not None

    def send_cmd(self, cmd, asynch=False):
        if self._conn is None:
            raise ValueError('ResServer:  No connection to server')
        self._conn.setblocking(not asynch)
        self._conn.send(bytes(cmd, 'utf-8'))

    def disconnect(self):
        if self._conn is None:
            return
        self._conn.close()
        self._sock.close()

if __name__ == '__main__':
    logger.setLevel(logging.DEBUG)
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.DEBUG)
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    srv = ResServer()
    srv.connect()
    while not srv.is_connected():
        print('Waiting for the client to connect...')
        time.sleep(5)
    while True:
        a = input("Type a command to send or type 'x' to exit:\n")
        if a == 'drain':
            srv.send_cmd(a)
        elif a == 'x':
            srv.disconnect()
            break
        else:
            print(f'unknown command "{a}".') 
        