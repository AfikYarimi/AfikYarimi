import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM) # AF_INET = IPv4, SOCK_STREAM = TCP
host = '127.0.0.1' # This is the local host
port = 12345 # Its just matters that it is above 1024
server_socket.bind((host, port))
server_socket.listen(1)
new_sock, client_address = server_socket.accept()
data = new_sock.recv(1024)
print(f"Data recived:\n{data.decode()}\nFrom:\n{client_address}")
my_msg = "Message Recived, Exercise 2 working properly :)"
new_sock.send(my_msg.encode())
new_sock.close()
server_socket.close()