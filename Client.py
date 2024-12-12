#!/usr/bin/env python3    

#####################################################################################
#   Author:         Kody Knight & Ian Beck
#   Major:          Computer Science
#   Creation Date:  November 26, 2024
#   Due Date:       December 12 , 2024
#   Course:         CPSC 328
#   Professor:      Schwesinger
#   Filename:       fileclient.py
#   Purpose:        
#       Demonstates the knowledge of the semester as taught by Dr. Schwesinger.
#       Connects server and client together to send and recieve files
#####################################################################################

import argparse
import Library
import socket
import os
from zipfile import ZipFile

# buffer
BUFFER_SIZE = 1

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
        print(Library.Get_Data(Sock))
    except socket.error as e:
        print("Socket Failed to connect:",e)
        Sock.close()
        exit()
    
    command = "start"
    while(command.lower() != "exit"): # if exit command is sent to or recieved from server terminate connection
        command = input("["+Current_Dir+"]$ ")
        if(Library.ErrorChecking(command)):
            if((command.lower()).startswith("lcd")):
                if(command.find(" ") != -1):
                    if(Root_Dir in command[command.find(" ")+1:]):
                        Current_Dir = command[command.find(" ")+1:]
                        os.chdir(Current_Dir)
                    else:
                        print("Client:\nInvalid Directory\0")
                else:
                    Current_Dir = Root_Dir
                print(Current_Dir)
            elif((command.lower()).startswith("lmkdir")):
                try:
                    os.mkdir(command[command.find(" ")+1:])
                    print("Client:\nDirectory made Successfully\0")
                except OSError as error:
                    print("Client:\n"+error+"\0")
            elif((command.lower().startswith("lls"))):
                if(command.lower() == "lls"):
                    print("Client:\0")
                    for item in os.listdir(Current_Dir):
                        print(str(item))
                else:
                    try:
                        if(os.path.isdir(command[command.find(" ")+1:])):
                            print("Client:\n" + os.listdir(command[command.find(" ")+1:])+"\0")
                    except:
                        print("Client:\nCould not display Directory\0")
            elif((command.lower().startswith("lpwd"))):
                try:
                    print("Client:\n"+Current_Dir+"\0")
                except:
                    print("Client:\nCould not print working directory\0")
            elif(command.lower().startswith("get")):
                Sock.sendall((command+"\0").encode())
                recur = False
                local_path = os.getcwd()
                if command.find("-R") >= 0:
                    recur = True
                    remote_path = command.split()[2]
                    try:
                        local_path = command.split()[3]
                    except:
                        local_path = remote_path
                else: 
                    remote_path = command.split()[1]
                    try:
                        local_path = command.split()[2]
                    except:
                        local_path = remote_path
                print(local_path.split("/")[-1])
                Library.receive_directory(Sock, local_path.split("/")[-1])
                print("Files transfered from " + remote_path+ "\0")
                os.chdir(Current_Dir)

            elif command.startswith("put"):
                Sock.sendall((command+"\0").encode())
                recur = False
                local_path = os.getcwd()
                remote_path = local_path
                if command.find("-R") >= 0:
                    recur = True
                    local_path = command.split()[2]
                    try:
                        remote_path = command.split()[3]
                    except:
                        remote_path = local_path
                else: 
                    local_path = command.split()[1]
                    try:
                        remote_path = command.split()[2]
                    except:
                        remote_path = local_path
                print(remote_path.split("/")[-1])
                Library.send_directory(Sock, remote_path, recur)
                print ("Directory zipped and sent\0")
            else:
                Sock.sendall((command+"\0").encode())
                command = Library.Get_Data(Sock)
                if(command.find("exit") != 1):
                    print("Server:\n" + command)
                else:
                    print("Server:\nUnexpected shutdown.")
        else:
            print("Client:\nCommand Not Recognized\0")
            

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