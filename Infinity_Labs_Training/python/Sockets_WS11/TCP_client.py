import socket
from time import sleep

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM) # AF_INET = IPv4, SOCK_DGRAM = TCP
host = '127.0.0.1' # This is the local host
port = 12345
server_address = (host, port)
client_socket.connect(server_address)
my_msg = "This is the first exercise of Sockets, WELL DONE !"
client_socket.send(my_msg.encode())
data = client_socket.recv(1024)
print(f"Data recived:\n{data.decode()}\nFrom:\n{server_address}")
sleep(100)
# client_socket.close()