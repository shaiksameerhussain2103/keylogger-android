import socket
import threading

def handle_client(conn, addr):
    print(f"Connection from {addr}")

    while True:
        data = conn.recv(1024)
        if not data:
            break

        info = data.decode()
        print(info)

    conn.close()

def start_server():
    server_ip = '0.0.0.0'  # Listen on all available interfaces
    server_port = 8080

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.bind((server_ip, server_port))
        server_socket.listen()

        print(f"Listening for incoming connections on {server_ip}:{server_port}")

        while True:
            conn, addr = server_socket.accept()
            client_handler = threading.Thread(target=handle_client, args=(conn, addr))
            client_handler.start()

if __name__ == "__main__":
    start_server()
