import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM) # AF_INET = IPv4, SOCK_DGRAM = UDP
host = '127.0.0.1' # This is the local host
port = 12345
server_address = (host, port)
my_msg = "This is the first exercise of Sockets, WELL DONE !"
client_socket.sendto(my_msg.encode(), server_address)
data, client_address = client_socket.recvfrom(1024)
print(f"Data recived:\n{data.decode()}\nFrom:\n{client_address}")
client_socket.close()