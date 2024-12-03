#!/usr/bin/env python3    

import argparse
import Library
import socket

# Buffer to handle the start and end request
BUFFER_SIZE = 64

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
    '''
    Data_Frag = (Client.recv(4)).decode()
    Data_Frag = (Client.recv(int(Data_Frag))).decode()
    return Data_Frag
    '''
    while(True):
        print("CHECK 1")
        Data_Frag = (Client.recv(BUFFER_SIZE)).decode()
        Data += Data_Frag
        if Data.endswith("\r\n"):
            print(Data)
            break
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
    print("Connected Succefully")
    
    command = "start"
    while(command.lower() != "exit"):
        command = input()
        if(Library.ErrorChecking(command)):
            print("CHECK 2")
            Sock.send(command.encode())
            Data = Get_Data(Sock)
        else:
            print("Command Not Recognized")
            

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