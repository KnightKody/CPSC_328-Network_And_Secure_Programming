#!/usr/bin/env python3

import socket
import threading
import os
import signal
import sys
import Library

clients = []
root_dir = None
curr_dir = None
server_socket = None

def handle_client(client_socket, client_address):
    try:
        client_socket.send(b"Connected to the server.\nType 'help' for available commands.\r\n")
        while True:
            data = client_socket.recv(1024).decode().strip()
            if not data:
                break
            
            command = data.split()[0]
            
            if command == "pwd":
                client_socket.send(f"{os.getcwd()}\r\n".encode())

            elif command == "ls":
                path = data[3:] if len(data) > 3 else "."
                if os.path.isdir(path):
                    files = "\n".join(os.listdir(path))
                    client_socket.send(f"{files}\r\n".encode())
                else:
                    client_socket.send(b"Invalid directory\r\n")

            elif command == "cd":
                path = data[3:] if len(data) > 3 else root_dir
                try:
                    if root_dir in path:
                        os.chdir(os.path.abspath(path))
                        client_socket.send(b"Directory changed successfully.\r\n")
                    else:
                        client_socket.send(b"Invalid Location.\r\n")
                except FileNotFoundError:
                    client_socket.send(b"Directory not found.\r\n")

            elif command == "mkdir":
                path = data[6:]
                try:
                    os.makedirs(path)
                    client_socket.send(b"Directory created successfully.\r\n")
                except FileExistsError:
                    client_socket.send(b"Directory already exists.\r\n")

            elif command.startswith("get"):
                recur = False
                if data.find("-R") != -1:
                    remote_path = data.split()[2]
                    try:
                        local_path = data.split()[3]
                    except:
                        local_path = curr_dir
                else: 
                    print(data.split())
                    remote_path = data.split()[1]
                    recur = True
                    try:
                        local_path = data.split()[2]
                    except:
                        local_path = curr_dir
                print(remote_path)
                if os.path.isdir(remote_path):
                    client_socket.send(b"DIR\r\n")
                    send_directory(client_socket, remote_path)
                """elif os.path.isfile(remote_path):
                    client_socket.send(f"{os.path.getsize(remote_path)}\r\n".encode())
                    with open(remote_path, "rb") as f:
                        client_socket.sendall(f.read())"""
                else:
                    client_socket.send(b"ERROR: File not found.\r\n")

            elif command == "put":
                parts = data.split()
                remote_path = parts[1] if len(parts) > 1 else "uploaded_file"
                size = int(client_socket.recv(1024).decode())
                with open(remote_path, "wb") as f:
                    f.write(client_socket.recv(size))
                client_socket.send(b"File uploaded successfully.\r\n")

            elif command == "help":
                help_text = (
                    "Commands available:\n"
                    "pwd - Display current directory\n"
                    "ls [path] - List files in directory\n"
                    "cd [path] - Change current directory\n"
                    "mkdir path - Create a new directory\n"
                    "get remote-path - Download file from server\n"
                    "put local-path - Upload file to server\n"
                    "exit - Quit the session\r\n"
                )
                client_socket.send(help_text.encode())

            elif command == "exit":
                client_socket.send(b"Goodbye!\r\n")
                break

            else:
                client_socket.send(b"Command not recognized.\r\n")

    finally:
        client_socket.close()

def shutdown_server(signum, frame):
    global server_socket
    for client in clients:
        try:
            client.send(b"Server is shutting down in 5 seconds.\r\n")
            client.close()
        except Exception:
            pass
    server_socket.close()
    sys.exit(0)

def main(port, directory):
    global curr_dir, server_socket
    root_dir = os.path.abspath(directory)
    os.chdir(root_dir)
    
    signal.signal(signal.SIGINT, shutdown_server)
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(("", port))
    server_socket.listen(5)
    print(f"Server started on port {port} serving {directory}")

    while True:
        client_socket, client_address = server_socket.accept()
        clients.append(client_socket)
        thread = threading.Thread(target=handle_client, args=(client_socket, client_address))
        thread.start()

if __name__ == "__main__":
    if len(sys.argv) != 5:
        print("Usage: python fileserver.py -p <port> -d <directory>")
        sys.exit(1)

    port = int(sys.argv[2])
    directory = sys.argv[4]
    main(port, directory)
