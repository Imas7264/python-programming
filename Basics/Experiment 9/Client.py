import socket

HOST = '127.0.0.1'
PORT = 65432

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
 client_socket.connect((HOST, PORT))

 while True:
  message = input("Enter your message for server: ")
  client_socket.sendall(message.encode())

  data = client_socket.recv(1024)
  print(f"Recieved from server: {data.decode()}")

  choice = input("Continue?: ")
  if choice != 'Y':
   break