#!/usr/bin/env python3    

import argparse
import Library
import socket
import os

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

'''
def Get_Data(Client):
    Data = ""
    while(True):
        Data_Frag = (Client.recv(BUFFER_SIZE)).decode()
        Data += Data_Frag
        if Data.endswith("\0"):
            break
    return Data[:-1]
'''

'''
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
'''


'''
    while(name != "\0"):
        name = Get_Data(Client)
        if name == "\0":
            break
        name = name[:-1] # remove null terminator
        print(name)
        if name.find(".") == -1:
            try:
                os.mkdir(name)
                print("Directory made: " + name)
                if recur:
                    os.path.chdir(name)
                    receive_directory(Client, name, recur)
            except:
                print("Could not make directory")   
        else:
            print(name)
            #File = open(name.replace("\0",""), "w")
            #File_Cont = Get_Data(Client)
            #File.write(File_Cont+"\0")
            #File.close()
'''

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
            else:
                Sock.sendall(command.encode())
                print("Server:\n" + Library.Get_Data(Sock))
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