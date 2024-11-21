#!/usr/bin/env python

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
    parser.add_argument('-n', type=str, nargs="?", default ="1", help='<string> number of string requested (default 1)')

    args = parser.parse_args()
    return args

# Function name:    Connection
# Description:      Handels the connection and send / revice of data from the socket client and server
# Parameters:       args - parsed arguments
# Return value      N/A
def Connection(args):
    sock = socket.socket()
    try:
        sock.connect((args.h, int(args.p)))
        Received_Data = sock.recv(BUFFER_SIZE)
        print(len(Received_Data),Received_Data)
        print(type(Received_Data))
    except socket.error:
        print("Socket Failed to connect")
        sock.close()
        exit()
    
    # Citing my sources for how to convert integer to big ediean in python 2.7.5
    # https://stackoverflow.com/questions/846038/convert-a-python-int-into-a-big-endian-string-of-bytes
    # The reason I did this is because I know how to do this in python 3.5+ with int.to_bytes and int.from_bytes but the school
    # Uses different versions of langauges
    Send_Data = struct.pack('>I',int(args.n))

    # Sends the request in big edien form for how many words to send back
    sock.sendall(Send_Data)
    for x in range(int(args.n)):
        # Recives the first two bytes of generated word to determin next bytes
        Received_Data = sock.recv(BYTE_SIZE)

        # Citing my sources for how to convert integer to big ediean in python 2.7.5
        # https://stackoverflow.com/questions/846038/convert-a-python-int-into-a-big-endian-string-of-bytes
        # The reason I did this is because I know how to do this in python 3.5+ with int.to_bytes and int.from_bytes but the school
        # Uses different versions of langauges
        Length = struct.unpack(">H",Received_Data)[0]

        Word = sock.recv(Length)
        print("Received string "+str(x+1)+": "+str(Word.decode()))
    # Shutsdown the write part of the socket so it can get the "END" promt from client
    sock.shutdown(socket.SHUT_WR)
    # Prints End Prompt
    print(sock.recv(BUFFER_SIZE))
    # Closes Socket
    sock.close()


# Function name:    main
# Description:      To initiate the process of Parse() and Connection()
# Parameters:       VOID
# Return value      N/A
def main():
    args = Parse()
    Connection(args)


if __name__ == "__main__":
    main()