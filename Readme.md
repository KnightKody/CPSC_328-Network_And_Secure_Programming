**File Server and Client Application**
======================================

**ID Block**
------------

*   **Author**: Kody Knight, Ian Beck, Justin Allen
    
*   **Major**: Computer Science
    
*   **Course**: CPSC 328
    
*   **Professor**: Schwesinger
    
*   **Assignment**: Final Project
    
*   **Due Date**: December 12, 2024
    

**How to Build and Run**
------------------------

### **Building the Project**

To build the project, use the provided Makefile:

make

This will compile the server (fileserver) and client (fileclient) executables.

### **Running the Server**

./fileserver -p \-d

*   \-p : The port number the server listens on (required).
    
*   \-d : The directory to serve files from (required).
    

Example:

./fileserver -p 8080 -d /home/fileserver

### **Running the Client**

./fileclient -h \-p

*   \-h : The hostname or IP address of the server (required).
    
*   \-p : The port number to connect to the server (required).
    

Example:

./fileclient -h localhost -p 8080

**File/Folder Manifest**
------------------------

### **Source Files**

*   **client.py**: Implements the client application with REPL commands to interact with the server.
    
*   **server.py**: Implements the server application to handle client requests concurrently.
    
*   **Library.py**: Provides utility functions and abstractions for file management, socket communication, and path security.
    

### **Configuration Files**

*   **Makefile**: Automates the build process for compiling the client and server applications.
    

### **Documentation**

*   **README.md**: Contains instructions, project details, and the implementation protocol.
    

**Responsibility List**
-----------------------

*   **Kody Knight**: Implemented the client application.
    
*   **Ian Beck**: Implemented the server application and managed project coordination.
    
*   **Justin Allen**: Developed the library/utility code and wrote the README documentation.
    

**Protocol**
------------

### **Client-Server Communication**

*   **Connection Setup**:
    
    *   The client establishes a TCP connection to the server using the provided host and port.
        
    *   The server responds with a "BEGIN" message upon connection. # needs updated
        
*   **Command Handling**:
    
    *   The client sends serialized commands to the server (e.g., JSON format). # edit accordingly
        
    *   The server processes commands and responds appropriately (e.g., file transfer, directory operations).

    *   Certain local commands do not send anything to the server and perm
        
*   **File Transfer**:
    
    *   Files are transmitted as encoded data with unique terminators for files and directories.
        
    *   Directories are recursively transferred if the -R flag is used.
        
*   **Graceful Shutdown**:
    
    *   The server sends the exit message to all connected clients upon receiving a SIGINT signal.
        
    *   Clients display the shutdown message and exit cleanly.
        

**Assumptions**
---------------

1.  The server restricts file and directory access to the specified directory and its subdirectories.
    
2.  All data exchanged between the client and server is encoded and sent as length-prefixed messages.
    
3.  Both client and server run on the same Python version (Python 3.8+).
    
4.  Network connections are reliable for the duration of the application runtime.
    

**Development Process**
-----------------------

### **Decisions**

1.  **Protocol**: A custom protocol was developed using JSON for command serialization and struct for length-prefixed messaging.
    
2.  **Security**: Path validation ensures that the server prevents directory traversal attacks.
    
3.  **Concurrency**: The server uses multiprocessing for handling multiple clients simultaneously.
    

### **Challenges and Solutions**

1.  **Handling SIGINT**:
    
    *   **Challenge**: Gracefully closing all client connections.
        
    *   **Solution**: Implemented a signal handler to broadcast a shutdown message and close sockets.
        
2.  **File Transfers**:
    
    *   **Challenge**: Ensuring integrity during file transfers.
        
    *   **Solution**: Used length-prefixed messages to handle large files and prevent truncation.
        
3.  **Concurrency**:
    
    *   **Challenge**: Preventing race conditions with shared resources.
        
    *   **Solution**: Isolated client sessions using independent processes.
        

**Status**
----------

*   **Current State**: Fully functional server and client applications meeting all specified requirements.
    
*   **Known Issues**: None reported.
    

**Testing**
-----------

### **Test Cases**

1.  **Connection Setup (Valid)**:
    
    *   **Input**: -h localhost -p 60000 (client), -p 60000 -d /. (server).
        
    *   **Expected Output**: Connection established, welcome message recieved.
        
2.  **Invalid Port**:
    
    *   **Input**: -h localhost -p 01.
        
    *   **Expected Output**: Client displays "Invalid port value."
        
3.  **File Transfer**:
    
    *   **Input**: get file.txt.
        
    *   **Expected Output**: File is downloaded to the client directory.
        
4.  **Graceful Shutdown**:
    
    *   **Input**: Server receives SIGINT.
        
    *   **Expected Output**: Clients display "Server shutting down in 5 seconds," then exit gracefully.

**Considerations for the Future**
---------------------------------

    *   In the future, the devs would like to consider implementing a simpler and more reliable method of 
    *   file transfer. We propose downloading the files from the host machine to a USB stick, attaching it 
    *   to a carrier pigeon for transmission, and after delivery it can be uploaded to the client directory.
