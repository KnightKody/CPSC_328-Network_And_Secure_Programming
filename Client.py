#!/usr/bin/env python3

# Author:           Kody Knight
# Major:            Computer Science
# Creation Date:    11/7/2024
# Due Date:         11/8/2024
# Course:           CPSC328
# Prof Name:        Dr. Schwesin
# Assignment:       #5
# Filename:         main.py
# Purpose:          To design a client that sends and recives strings in big edien form numbers

import argparse
import struct
import socket

# Buffer to handle the start and end request
BUFFER_SIZE = 4096
# Buffer to handle the size of inoming words without main buffer
BYTE_SIZE = 2


# Function name:    Parse
# Description:      Parse the user arguments feed in by the command line
# Parameters:       VOID
# Return value      parse_args() - Arguments from command line
def Parse():
    parser = argparse.ArgumentParser(description='Process HTTP request.', add_help=False)
    parser.add_argument('-h', type=str, nargs="?", required=True, help='<string> (required) host')
    parser.add_argument('-p', type=str, nargs="?", required=True, help='<string> (required) port')

    args = parser.parse_args()
    return args

def Get_Data(Client):
    Data = ""
    while(True):
        Data_Frag = Client.recv(BUFFER_SIZE).decode()
        if(Data_Frag == ""):
            break
        Data += Data_Frag
    return Data

# Function name:    Connection
# Description:      Handels the connection and send / revice of data from the socket client and server
# Parameters:       args - parsed arguments
# Return value      N/A
def Connection(args):
    Sock = socket.socket()
    try:
        Sock.connect((args.h, int(args.p)))
    except socket.error as e:
        print("Socket Failed to connect:",e)
        Sock.close()
        exit()
    
    B_Flag = False
    while(True):
        Data = Get_Data(Sock)
        if(Data.upper() == "BEGIN" and B_Flag == False):
            print("BEGIN Recived")
            B_Flag = True

    Sock.close()


# Function name:    main
# Description:      To initiate the process of Parse() and Connection()
# Parameters:       VOID
# Return value      N/A
def main():
    args = Parse()
    Connection(args)


if __name__ == "__main__":
    main()