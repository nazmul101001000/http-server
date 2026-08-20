import os
import socket
from threading import Thread


class Server:
  Clients = []

  def __init__(self, HOST, PORT):
    self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    self.socket.bind((HOST, PORT))
    self.socket.listen(1)
    print("Server waiting for connection...")

  def listen(self):
    while True:
      client_socket, address = self.socket.accept()
      print("Connection from: " + str(address))

      client_name = client_socket.recv(1024).decode()
      client = {"client_name": client_name, "client_socket": client_socket}

      self.broadcast_message(client_name, client_name + " has joined the chat")

      Server.Clients.append(client)
      Thread(target=self.handle_new_client, args=(client,)).start()

  def handle_new_client(self, client):
    client_name = client["client_name"]
    client_socket = client["client_socket"]

    while True:
      try:
        client_message = client_socket.recv(1024).decode()

        if (
            client_message.strip() == client_name + ": bye"
            or not client_message.strip()
        ):
          self.broadcast_message(
              client_name, client_name + " has left the chat!"
          )
          if client in Server.Clients:
            Server.Clients.remove(client)
          client_socket.close()
          break
        else:
          self.broadcast_message(client_name, client_message)
      except (ConnectionResetError, BrokenPipeError):
        self.broadcast_message(client_name, client_name + " has left the chat!")
        if client in Server.Clients:
          Server.Clients.remove(client)
        client_socket.close()
        break

  def broadcast_message(self, sender_name, message):
    for client in Server.Clients.copy():
      client_socket = client["client_socket"]
      client_name = client["client_name"]
      if client_name != sender_name:
        try:
          client_socket.send(message.encode())
        except Exception:
          # Handle broken connections gracefully
          pass


if __name__ == "__main__":
  server = Server("localhost", 9999)
  server.listen()