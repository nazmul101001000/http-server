import socket
from threading import Thread
import os


class Client:

  def __init__(self, HOST, PORT):
    self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    self.socket.connect((HOST, PORT))
    self.name = input("Enter your name: ")

    self.talk_to_server()

  def talk_to_server(self):
    # Send client name to server upon connecting
    self.socket.send(self.name.encode())

    # Start listener thread (daemon thread exits when the main thread exits)
    recv_thread = Thread(target=self.receive_message, daemon=True)
    recv_thread.start()

    # Start sending messages in the main thread
    self.send_message()

  def send_message(self):
    while True:
      try:
        client_input = input("")
        client_message = f"{self.name}: {client_input}"
        self.socket.send(client_message.encode())

        # Exit loop if user types exit command
        if client_input.strip() == "bye":
          self.socket.close()
          break
      except (BrokerPipeError, ConnectionResetError):
        print("Disconnected from server.")
        break

  def receive_message(self):
    while True:
      try:
        server_message = self.socket.recv(1024).decode()
        if not server_message:
          print("\nServer closed the connection.")
          break
        # Print incoming messages with red ANSI formatting
        print("\033[1;31;40m" + server_message + "\033[0m")
      except Exception:
        break


if __name__ == "__main__":
  Client("localhost", 9999)  # Matched port to your server code (9999)