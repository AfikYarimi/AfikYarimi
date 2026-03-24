import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM) # AF_INET = IPv4, SOCK_DGRAM = UDP
host = '127.0.0.1' # This is the local host
port = 12345
server_socket.bind((host, port))
data, client_address = server_socket.recvfrom(1024)
print(f"Data recived:\n{data.decode()}\nFrom:\n{client_address}")
my_msg = "Message Recived, Exercise 1 working properly :)"
server_socket.sendto(my_msg.encode(), client_address)
server_socket.close()