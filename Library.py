#!/usr/bin/env python3

#####################################################################################
#   Author:         Justin Allen
#   Major:          Computer Science
#   Creation Date:  November 26, 2024
#   Due Date:       December 12 , 2024
#   Course:         CPSC 328
#   Professor:      Schwesinger
#   Filename:       Library.py
#   Purpose:        
#       Provides utility functions and abstractions for the client and server to 
#       streamline operations, such as socket communication, file management, 
#       and secure directory handling. Designed to facilitate modular implementation 
#       for the file server and client applications.
#####################################################################################

import os
import json
import struct
import socket

BUFFER_SIZE = 4096  # Buffer size for socket communication

#####################################################################################
#   Function:       ErrorChecking
#   Description:    Validates whether the incoming string starts with a valid command.
#
#   Parameters:     data: The string to validate.
#
#   Return Value:   True if the string starts with a valid command, otherwise False.
#
#   Citation:       General string handling and command parsing approach inspired by
#                   Python string operations documentation:
#                   https://docs.python.org/3/library/stdtypes.html#string-methods
#####################################################################################
def ErrorChecking(data):
    # Extract the first word before any space
    command = data.split(" ", 1)[0]  # Splits the string and takes the first part
    if command == "exit":
        return True
    elif command == "cd":
        return True
    elif command == "get":
        return True
    elif command == "put":
        return True
    elif command == "ls":
        return True
    elif command == "pwd":
        return True
    elif command == "mkdir":
        return True
    elif command == "help":
        return True
    elif command == "lcd":
        return True
    elif command == "lls":
        return True
    elif command == "lpwd":
        return True
    elif command == "lmkdir":
        return True
    else:
        # If no valid command is matched, return False
        return False

#####################################################################################
#   Function:       serialize
#   Description:    Serializes a Python object to JSON format and encodes it to bytes.
#
#   Parameters:     data: The Python object to serialize.
#
#   Return Value:   Bytes representation of the serialized data.
#
#   Citation:       Inspired by Python's JSON module documentation:
#                   https://docs.python.org/3/library/json.html
#####################################################################################
def serialize(data):
    return json.dumps(data).encode()

#####################################################################################
#   Function:       deserialize
#   Description:    Decodes bytes to a Python object from JSON format.
#
#   Parameters:     data: The bytes to deserialize.
#
#   Return Value:   Python object deserialized from the bytes.
#
#   Citation:       Inspired by Python's JSON module documentation:
#                   https://docs.python.org/3/library/json.html
#####################################################################################
def deserialize(data):
    return json.loads(data.decode())

#####################################################################################
#   Function:       send_data
#   Description:    Sends serialized data over a socket with a length prefix.
#
#   Parameters:     sock: The socket to send data through.
#                   data: The Python object to send.
#
#   Return Value:   None
#
#   Citation:       Length-prefixed messaging concept inspired by Python socket 
#                   programming documentation:
#                   https://docs.python.org/3/library/socket.html
#####################################################################################
def send_data(sock, data):
    serialized_data = serialize(data)
    length = len(serialized_data)
    sock.sendall(struct.pack(">I", length) + serialized_data)

#####################################################################################
#   Function:       receive_data
#   Description:    Receives data from a socket. First reads the length prefix, 
#                   then the actual data.
#
#   Parameters:     sock: The socket to receive data from.
#
#   Return Value:   The deserialized Python object received from the socket.
#
#   Citation:       Socket handling and struct module usage inspired by Python socket 
#                   programming documentation:
#                   https://docs.python.org/3/library/socket.html
#####################################################################################
def receive_data(sock):
    length_bytes = sock.recv(4)
    if not length_bytes:
        raise ConnectionError("Socket connection closed.")
    length = struct.unpack(">I", length_bytes)[0]
    data = sock.recv(length)
    return deserialize(data)

#####################################################################################
#   Function:       secure_path
#   Description:    Resolves a target path relative to a base directory and ensures 
#                   it doesn't escape the allowed directory tree.
#
#   Parameters:     base_dir: The base directory to restrict to.
#                   target_path: The target path to resolve.
#
#   Return Value:   The resolved absolute path if secure.
#
#   Citation:       Path validation concept based on Python os.path module documentation:
#                   https://docs.python.org/3/library/os.path.html
#####################################################################################
def secure_path(base_dir, target_path):
    resolved_path = os.path.abspath(os.path.join(base_dir, target_path))
    if not resolved_path.startswith(os.path.abspath(base_dir)):
        raise PermissionError("Attempt to access a restricted path.")
    return resolved_path

#####################################################################################
#   Function:       list_directory
#   Description:    Lists the contents of a directory.
#
#   Parameters:     path: The directory path.
#
#   Return Value:   A list of file and directory names in the specified path.
#
#   Citation:       Directory listing functionality based on Python os module documentation:
#                   https://docs.python.org/3/library/os.html
#####################################################################################
def list_directory(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f"Directory not found: {path}")
    return os.listdir(path)

#####################################################################################
#   Function:       read_file
#   Description:    Reads the contents of a file.
#
#   Parameters:     path: The file path.
#
#   Return Value:   The contents of the file as bytes.
#
#   Citation:       File reading techniques inspired by Python file handling documentation:
#                   https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files
#####################################################################################
def read_file(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f"File not found: {path}")
    with open(path, 'rb') as file:
        return file.read()

#####################################################################################
#   Function:       write_file
#   Description:    Writes data to a file.
#
#   Parameters:     path: The file path.
#                   data: The data to write.
#
#   Return Value:   None
#
#   Citation:       File writing techniques inspired by Python file handling documentation:
#                   https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files
#####################################################################################
def write_file(path, data):
    with open(path, 'wb') as file:
        file.write(data)

#####################################################################################
#   Function:       create_directory
#   Description:    Creates a directory if it does not exist.
#
#   Parameters:     path: The directory path to create.
#
#   Return Value:   None
#
#   Citation:       Directory creation concept from Python os.makedirs documentation:
#                   https://docs.python.org/3/library/os.html
#####################################################################################
def create_directory(path):
    os.makedirs(path, exist_ok=True)

#####################################################################################
#   Function:       change_directory
#   Description:    Changes the current directory for a session, ensuring it remains 
#                   within the base directory.
#
#   Parameters:     base_dir: The base directory to restrict to.
#                   target_path: The target directory to change to.
#
#   Return Value:   The new current directory.
#
#   Citation:       Directory changing concept from Python os module documentation:
#                   https://docs.python.org/3/library/os.html
#####################################################################################
def change_directory(base_dir, target_path):
    resolved_path = secure_path(base_dir, target_path)
    if not os.path.exists(resolved_path):
        raise FileNotFoundError(f"Directory not found: {target_path}")
    os.chdir(resolved_path)
    return os.getcwd()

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

def receive_directory(Client, local_path, recur):
    while True:
        Name = Get_Data(Client)
        print(Name)
        if(Name == "#EOF" or Name == "#EOD"):
            return
        elif(Name.find(".") >= 0):
            File = open(Name, "w")
            Contents = Get_Data(Client)
            if(Contents == "#EOF"):
                return
            File.write(Contents)
            File.close()
        elif(recur == True):
            P = local_path
            os.mkdir(Name)
            os.chdir(Name)
            local_path += "/"+Name
            receive_directory(Client,local_path, recur)
            print(P)
            print(os.getcwd())
            if (os.path.isdir(P)):
                os.chdir(P)

def Get_Data(Client):
    Data = ""
    while(True):
        Data_Frag = (Client.recv(BUFFER_SIZE)).decode()
        Data += Data_Frag
        if Data.endswith("\0"):
            break
    return Data[:-1]