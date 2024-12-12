#!/usr/bin/env python3    

import argparse
import Library
import socket
import os
from zipfile import ZipFile

# Buffer to handle the start and end request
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
    print("Connected Succefully")
    #print(Current_Dir)
    
    command = "start"
    while(command.lower() != "exit"):
        command = input("["+Current_Dir+"]$ ")
        if(Library.ErrorChecking(command)):
            if((command.lower()).startswith("lcd")):
                if(command.find(" ") != -1):
                    if(Root_Dir in command[command.find(" ")+1:]):
                        Current_Dir = command[command.find(" ")+1:]
                        os.chdir(Current_Dir)
                    else:
                        print("Client: Invalid Directory\0")
                else:
                    Current_Dir = Root_Dir
                print(Current_Dir)
            elif((command.lower()).startswith("lmkdir")): #Add for when argument is empty; return error
                try:
                    os.mkdir(command[command.find(" ")+1:])
                    print("Client: Directory made Successfully\0")
                except OSError as error:
                    print("Client: "+error+"\0")
            elif((command.lower().startswith("lls"))): # prettify?
                if(command.lower() == "lls"):
                    print("Client: " + str(os.listdir(Current_Dir))+"\0")
                else:
                    try:
                        if(os.path.isdir(command[command.find(" ")+1:])):
                            print("Client: " + os.listdir(command[command.find(" ")+1:])+"\0")
                    except:
                        print("Client: Could not display Directory\0")
            elif((command.lower().startswith("lpwd"))):#WORKS
            #/home/students.kutztown.edu/kknig958/CPSC328/HW7/Test
                try:
                    print("Client: "+Current_Dir+"\0")
                except:
                    print("Client: Could not print working directory\0")
            elif(command.lower().startswith("get")):
                Sock.sendall(command.encode())
                recur = True
                if command.find("-R") == -1:
                    recur = False
                print("Recur: ", recur)
                local_path = Library.Get_Data(Sock)
                local_name = local_path.split("/")[-1]
                local_path = Current_Dir + "/" + local_name
                os.mkdir(local_path)
                os.chdir(local_path)
                Library.receive_directory(Sock, local_path, recur)
                print("EXITS")
                os.chdir(Current_Dir)
                
                #Data = Get_Data(Sock)
                #print(Data)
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
                print ("Directory zipped and sent")

                '''print(remote_path.split("/")[-1])
                with ZipFile(remote_path.split("/")[-1]+".zip",'w',ZipFile.ZIP_DEFLATED) as zip:
                    for file in os.listdir(remote_path):
                        if recur == False:
                            if(not os.path.isdir(file)):
                                zip.write(file)
                        else:
                            zip.write(file)
                zip.close()
                print("All Files zipped successfully")
                File = open(remote_path+".zip",'r')
                Sock.sendall((File.read()+"\0").encode())
                '''
                """
                P = os.getcwd()
                if os.path.isdir(local_path):
                    print(remote_path, local_path, recur)
                    os.chdir(local_path)
                    #Sock.sendall((remote_path+"\0").encode())
                    print("Entering send_directory")
                    Library.send_directory(Sock, local_path, recur)
                    print("Exiting send_directory")
                    os.chdir(P)
                    Sock.sendall(("#EOF\0").encode())
                else:
                    Sock.sendall(b"ERROR: Directory not found.\0")
                """
            else:
                Sock.sendall((command+"\0").encode())
                print("Server:" + Library.Get_Data(Sock))
        else:
            print("Client: Command Not Recognized\0")

# Commands to Implement
# ADD \0 to print statements
# get [-R] remote-path [local-path] – Retrieve the remote-path and store it on the local machine. If the local path name is not specified, it is given the same name it has on the remote machine.
# get -R Current_Dir=remote-path if(!local-path): -> mkdir local-path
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