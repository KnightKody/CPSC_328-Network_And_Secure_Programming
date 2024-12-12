#!/usr/bin/env python3

import socket
from zipfile import ZipFile
import threading
import os
import signal
import sys
import Library
import argparse

clients = []
root_dir = ""
server_socket = None

'''
# Function name:    send_directory
# Description:      
# Parameters:       
# Return value      N/A
def send_directory(client_socket, remote_path, recur):
    Files = os.listdir(remote_path)
    for File in Files:
        print(remote_path,File,recur)
        print(repr(File))
        #print(os.path.isdir(File))
        if(os.path.isdir(File) and recur == True):
            client_socket.send((File+"\0").encode())
            New_Dir = remote_path+"/"+File
            print(New_Dir)
            os.chdir(New_Dir)
            send_directory(client_socket, New_Dir, recur)
            os.chdir(remote_path)
            client_socket.send(("#EOD\0").encode())
        if(os.path.isfile(File)):
            client_socket.sendall((File+"\0").encode())
            File_Contents = open(File, "r").read()+"\0"
            client_socket.sendall((str(File_Contents)).encode())
        else:
            continue
'''


def handle_client(client_socket, client_address):
    global root_dir
    try:
        curr_dir = os.getcwd
        print("Server Started")
        client_socket.sendall(b"Connected to the server.\nType 'help' for available commands.\0")
        while True:
            data = Library.Get_Data(client_socket)
            print(data)
            if not data:
                break
            
            command = data.split()[0]
            
            if command == "pwd":
                client_socket.sendall(f"{os.getcwd()}\0".encode())

            elif command == "ls":
                path = data[3:] if len(data) > 3 else "."
                if os.path.isdir(path):
                    files = "\n".join(os.listdir(path))
                    client_socket.sendall(f"{files}\0".encode())
                else:
                    client_socket.sendall(b"Invalid directory\0")

            elif command == "cd":
                path = data[3:] if len(data) > 3 else root_dir
                try:
                    if root_dir in path:
                        os.chdir(os.path.abspath(path))
                        client_socket.sendall(b"Directory changed successfully.\0")
                    else:
                        client_socket.sendall(b"Invalid Location.\0")
                except FileNotFoundError:
                    client_socket.sendall(b"Directory not found.\0")

            elif command == "mkdir":
                path = data[6:]
                try:
                    os.makedirs(path)
                    client_socket.sendall(b"Directory created successfully.\0")
                except FileExistsError:
                    client_socket.sendall(b"Directory already exists.\0")

            elif command.startswith("get"):
                recur = False
                local_path = root_dir
                remote_path = data.split()[1]
                if data.find("-R") >= 0:
                    remote_path = data.split()[2]
                    recur = True
                    try:
                        local_path = data.split()[3]
                    except:
                        local_path = remote_path
                else: 
                    remote_path = data.split()[1]
                    try:
                        local_path = data.split()[2]
                    except:
                        local_path = remote_path
                
                print(remote_path.split("/")[-1])
                with ZipFile(remote_path.split("/")[-1]+".zip",'w') as zip:
                    for file in os.listdir(remote_path):
                        if recur == False:
                            if(not os.path.isdir(file)):
                                zip.write(file)
                        else:
                            zip.write(file)
                zip.close()
                print("All Files zipped successfully")
                File = open(remote_path+".zip",'r')
                client_socket.sendall((File.read()+"\0").encode())
                '''
                P = os.getcwd()
                if os.path.isdir(remote_path):
                    print(remote_path, local_path,recur)
                    os.chdir(remote_path)
                    client_socket.sendall((local_path+"\0").encode())
                    print("Entering send_directory")
                    Library.send_directory(client_socket, remote_path, recur)
                    print("Exiting send_directory")
                    os.chdir(P)
                    client_socket.sendall(("#EOF\0").encode())
                else:
                    client_socket.sendall(b"ERROR: Directory not found.\0")
                    '''
            elif command.startswith("put"):
                recur = True
                P = os.getcwd()
                if(data.find("-R") == -1):
                    recur = False
                    local_path = data.split()[1]
                    try:
                        remote_path = data.split()[2]
                    except:
                        remote_path = local_path
                else:
                    local_path = data.split()[2]
                    try:
                        remote_path = data.split()[3]
                    except:
                        remote_path = local_path
                Library.receive_directory(client_socket,remote_path.split("/")[-1])
                '''
                print(local_path)
                os.mkdir(local_path.split("/")[-1])
                os.chdir(local_path.split("/")[-1])
                print("Start Receiving")
                Library.receive_directory(client_socket, remote_path, recur)
                print("Finish Receiving")
                os.chdir(P)
                '''
            elif command == "help":
                help_text = (
                    "Commands available:\n"
                    "pwd - Display current directory\n"
                    "ls [path] - List files in directory\n"
                    "cd [path] - Change current directory\n"
                    "mkdir path - Create a new directory\n"
                    "get remote-path - Download file from server\n"
                    "put local-path - Upload file to server\n"
                    "exit - Quit the session\0"
                )
                client_socket.sendall(help_text.encode())

            elif command == "exit":
                client_socket.sendall(b"Goodbye!\0")
                break

            else:
                client_socket.sendall(b"Command not recognized.\0")

    finally:
        client_socket.close()

def shutdown_server(signum, frame):
    global server_socket
    for client in clients:
        try:
            client.sendall(b"Server is shutting down in 5 seconds.\0")
            client.close()
        except Exception:
            pass
    server_socket.close()
    sys.exit(0)

def Parse():
    parser = argparse.ArgumentParser(description='Process HTTP request.', add_help=False)
    parser.add_argument('-d', type=str, nargs="?", default=os.getcwd(), help='<string> (required) Directory')
    parser.add_argument('-p', type=str, nargs="?", required=True, help='<string> (required) Port')

    args = parser.parse_args()
    return args

def main(port, directory):
    global server_socket, root_dir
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
    args = Parse()
    port = int(args.p)
    directory = args.d
    main(port, directory)
