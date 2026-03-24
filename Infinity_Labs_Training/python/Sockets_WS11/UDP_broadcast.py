import socket

broad_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
broad_socket.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1) # SOL_SCOKET - Apply to sockets levels options
broadcast_address = ('255.255.255.255', 12345)
my_msg = "Hi, its Afik, I am sending you all messages."
broad_socket.sendto(my_msg.encode(), broadcast_address)
data, client_address = broad_socket.recvfrom(1024)
print(data.decode())
print(client_address)
broad_socket.close()