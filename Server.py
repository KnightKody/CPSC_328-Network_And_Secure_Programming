#!/usr/bin/env python3

# Author:           Kody Knight
# Major:            Computer Science
# Creation Date:    11/14/2024
# Due Date:         11/15/2024
# Course:           CPSC328
# Prof Name:        Dr. Schwesin
# Assignment:       #6
# Filename:         main.py
# Purpose:          To handle a client request and devlop the server side with fork implementation for project 5.

import os
import socket
import threading
import signal
import sys
from pathlib import Path

# Global variables
clients = []
running = True
base_directory = None

# Handle SIGINT for graceful shutdown
def signal_handler(sig, frame):
    global running
    running = False
    print("\n[SERVER] Shutting down in 5 seconds...")
    for client_socket, _ in clients:
        try:
            client_socket.send(b"Server shutting down in 5 seconds.\n")
        except:
            pass
    for t in range(5, 0, -1):
        print("[SERVER] Shutting down in", t, "...")
        sys.stdout.flush()
        #time.sleep(1)
    for client_socket, _ in clients:
        client_socket.close()
    sys.exit(0)

# Handle a client connection
def handle_client(client_socket, client_address):
    print("[SERVER] Client connected: ", client_address)
    # response = b"BEGIN\r\n"
    # client_socket.sendall(response)
    while running:
        try:
            request = client_socket.recv(1024).decode('utf-8')
            if not request:
                break
            response = process_command(request.strip()) + "\r\n"
            client_socket.send(response.encode('utf-8'))
        except Exception as e:
            print("[SERVER] Error with client ", client_address, ":", e)
            break
    print("[SERVER] Client disconnected: ", client_address)
    client_socket.close()

# Process client commands
def process_command(command):
    #global base_directory
    try:
        args = command.split()
        cmd = args[0]
        if cmd == "ls":
            path = args[1] if len(args) > 1 else "."
            full_path = (Path(base_directory) / path).resolve()
            print(full_path)
            if base_directory not in str(full_path):
                return "Access denied."
            if os.path.isdir(full_path):
                return "\n".join(os.listdir(full_path))
            return "Not a directory."
        elif cmd == "cd":
            path = args[1] if len(args) > 1 else "."
            full_path = (Path(base_directory) / path).resolve()
            if base_directory not in str(full_path):
                return "Access denied."
            if os.path.isdir(full_path):
                os.chdir(path)
                return "Changed directory."
        elif cmd == "pwd":
            return str(base_directory)
        elif cmd == "mkdir":
            path = args[1]
            full_path = (Path(base_directory) / path).resolve()
            if base_directory not in str(full_path):
                return "Access denied."
            os.mkdir(path, exist_ok=True)
            return "Directory created."
        elif cmd == "exit":
            return "Goodbye."
        else:
            return "Unknown command: " + cmd
    except Exception as e:
        return e

def main():
    global base_directory
    """if len(sys.argv) != 5 or sys.argv[1] != "-p" or sys.argv[3] != "-d":
        print("Usage: fileserver.py -p <port> -d <directory>")
        return"""

    port = int(sys.argv[2])
    base_directory = Path(sys.argv[4]).resolve()
    print(base_directory)

    if not os.path.isdir(base_directory):
        print("Error: ", base_directory, " is not a valid directory.")
        return

    signal.signal(signal.SIGINT, signal_handler)

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind(("0.0.0.0", port))
    server_socket.listen(5)
    print("[SERVER] Listening on port", port)

    while running:
        try:
            client_socket, client_address = server_socket.accept()
            clients.append((client_socket, client_address))
            client_thread = threading.Thread(target=handle_client, args=(client_socket, client_address))
            client_thread.start()
        except Exception as e:
            print("[SERVER] Error accepting connections: ", e)
            break

if __name__ == "__main__":
    main()