import socket
import select

def accept_client(serv_sock, sock_lst, sock_dct):
    new_sock, client_address = serv_sock.accept()
    new_sock.setblocking(False)
    sock_lst.append(new_sock)
    sock_dct[new_sock] = client_address
    return new_sock

def remove_sock(sock, sock_lst, sock_dct):
    sock_lst.remove(sock)
    del sock_dct[sock]
    sock.close()

def recive_data(sock, msg_lst, sock_lst, sock_dct):
    data = sock.recv(1024)
    new_msg = data.decode()
    if new_msg == "":
        remove_sock(sock, sock_lst, sock_dct)
    else:
        msg_lst.append(new_msg)
        print(new_msg)
        print(f"From:\n{sock_dct[sock]}")



server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
host = '127.0.0.1' # This is the local host
port = 12345 # Its just matters that it is above 1024
server_socket.bind((host, port))
server_socket.listen(10)
server_socket.setblocking(False)
sockets_lst = [server_socket]
outputs = []
sockets_dict = {}
msgs_recived = []

while True:
    readable, writable, exceptional = select.select(sockets_lst, outputs, sockets_lst)
    for sock in readable:
        if sock is server_socket:
            new_sock = accept_client(sock, sockets_lst, sockets_dict)
            outputs.append(new_sock)
        else:
            recive_data(sock,msgs_recived, sockets_lst, sockets_dict)

    for sock in writable:
        if sock is server_socket:
            pass
        else:
            sock.send(b"Hi, i am your server, we connected properly.")
            outputs.remove(sock)

    for sock in exceptional:
        remove_sock(sock, sockets_lst, sockets_dict)

