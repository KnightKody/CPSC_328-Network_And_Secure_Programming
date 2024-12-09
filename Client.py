#!/usr/bin/env python3    

import argparse
import Library
import socket
import os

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
    while(True):
        Data_Frag = (Client.recv(BUFFER_SIZE)).decode()
        Data += Data_Frag
        if Data.endswith("\r\n"):
            break
    return Data

# Function name:    Connection
# Description:      Handels the connection and send / revice of data from the socket client and server
# Parameters:       args - parsed arguments
# Return value      N/A
def Connection(args):
    Root_Dir = os.getcwd()
    Current_Dir = os.getcwd()
    Sock = socket.socket()
    try:
        Sock.connect((args.h, int(args.p)))
    except socket.error as e:
        print("Socket Failed to connect:",e)
        Sock.close()
        exit()
    #print("Connected Succefully")
    #print(Current_Dir)
    
    command = "start"
    while(command.lower() != "exit"):
        command = input("["+Current_Dir+"]$ ")
        if(Library.ErrorChecking(command)):
            if((command.lower()).startswith("lcd")):
                if(command.find(" ") != -1):
                    if(Root_Dir in command[command.find(" ")+1:]):
                        Current_Dir = command[command.find(" ")+1:]
                    else:
                        print("Invalid Directory")
                else:
                    Current_Dir = Root_Dir
                print(Current_Dir)
            elif((command.lower()).startswith("lmkdir")):
                try:
                    os.mkdir(command[command.find(" ")+1:])
                    print("Directory made Successfully")
                except OSError as error:
                    print(error)
            elif((command.lower().startswith("lls"))):
                try:
                    if(os.path.isdir(command[command.find(" ")+1:])):
                        print(os.listdir(command[command.find(" "):]))
                    else:
                        print(os.listdir(Current_Dir))
                except:
                    print("Could not display Current Directory")
            else:
                Sock.send(command.encode())
                Data = Get_Data(Sock)
                print(Data)
        else:
            print("Command Not Recognized")

# Commands to Implement
# lls [path] - Display local directory listing of either path or current directory if path is not specified
# lmkdir path - create local directory specified by path
# lpwd - print local working dir
# ls [path] - display a remote directory listing of either path or the current directory if path is not specified
# put [-R] local-path [remote-path] uploda local-path and store it on the remote machine. if remote path not specified, it is given the same name it has on the local machine (if -R then recursively)
            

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