#!/usr/bin/env python

# Author:           Kody Knight
# Major:            Computer Science
# Creation Date:    11/14/2024
# Due Date:         11/15/2024
# Course:           CPSC328
# Prof Name:        Dr. Schwesin
# Assignment:       #6
# Filename:         main.py
# Purpose:          To handle a client request and devlop the server side with fork implementation for project 5.

import argparse
import socket
import struct
import signal
import random
import multiprocessing

#Client = 0

# Function name:    Parse
# Description:      Parse the user arguments feed in by the command line
# Parameters:       VOID
# Return value      parse_args() - Arguments from command line
def Parse():
    parser = argparse.ArgumentParser(description='Process server request.', add_help=False)
    parser.add_argument('-p', type=str, nargs="?", required=True, help='<string> (required) port')
    parser.add_argument('-f', type=str, nargs="?", required=True, help='<string> (required) file to read string data from')

    args = parser.parse_args()
    return args

# Function name:    Signal_handler
# Description:      To handle the signal event triggered by a keybord interupt
# Parameters:       Sig: keybaord interupt, Frame: the defined function
# Return value      NA
def signal_handler(Sig, Frame):
    print()
    #Sock.close()
    exit()

# Function name:    Connection
# Description:      To handle the server request from the client using multithreading / forking
# Parameters:       SIG: keybaord interupt, frame: the defined function
# Return value      NA
def Connection(Client, Word):
    try:
        Start = struct.pack('>I',5)+"BEGIN"
        print("Sending \"BEGIN\"")
        Client.sendall(Start[2:])
        Number = Client.recv(4)
        # cite: https://docs.python.org/3/library/struct.html
        Number = struct.unpack(">I",Number)[0]
        print("Received "+str(Number))

        for x in range(Number):
            String = Word[random.randint(0,len(Word)-1)]
            print("Sending string "+str(x+1)+": "+str(String))
            #cite: https://docs.python.org/3/library/struct.html
            Send_Data = struct.pack('>H',len(String))+String
            Client.sendall(Send_Data)

        print("Waiting for client to close its write end")

        while True:
            if Client.recv(1024) == b'':
                print("Client closed its write end")
                print("Sending \"END\"")
                #cite https://docs.python.org/3/library/struct.html
                Client.sendall(struct.pack('>I',3)[2:] +"END")
                return

    except socket.error as e:
        print("Socket Error: "+ str(e))
    
    finally:
        print("Closing Client Connection")
        Client.close()

# Function name:    main
# Description:      To fork and run the process
# Parameters:       NA
# Return value      NA
def main():
    signal.signal(signal.SIGINT, signal_handler)
    Args = Parse()
    Word = []
    try:
        with open(Args.f,'r') as file:
            for line in file:
                Word.append(line[:len(line)-1])

    except IOError as e:
        print("Error reading file: " + str(e))
        exit()

    try:
        Sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    except socket.error as e:
        print("Socket Creation Failed: " + str(e))
        exit()
    
    try:
        Sock.bind(('',int(Args.p)))

    except:
        print("Socket Binding Failed")
        exit()
    
    Sock.listen(5)

    while True:
        Conn = Sock.accept()
        client_process = multiprocessing.Process(target=Connection, args=(Conn[0],Word))
        client_process.start()

if __name__ == "__main__":
    main()