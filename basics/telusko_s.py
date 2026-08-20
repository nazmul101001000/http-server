import socket

s = socket.socket()
print('socket created')

s.bind(('localhost', 9999))

s.listen(3)
print('Waiting for connections: ')

while True:
  conn, addr = s.accept()
  name = conn.recv(1024).decode()
  print('Connected with ', addr, name)
  
  conn.send(bytes('socket programming', 'utf-8'))
  conn.close()

