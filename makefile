# Compiler and flags
PYTHON = python3

# Targets
CLIENT = fileclient
SERVER = fileserver

# Source files
CLIENT_SRC = client.py
SERVER_SRC = server.py
LIBRARY_SRC = Library.py

# Build the client executable
$(CLIENT): $(CLIENT_SRC) $(LIBRARY_SRC)
	@echo "Building $(CLIENT)..."
	@cp $(CLIENT_SRC) $(CLIENT)
	@chmod +x $(CLIENT)
	@echo "$(CLIENT) built successfully!"

# Build the server executable
$(SERVER): $(SERVER_SRC) $(LIBRARY_SRC)
	@echo "Building $(SERVER)..."
	@cp $(SERVER_SRC) $(SERVER)
	@chmod +x $(SERVER)
	@echo "$(SERVER) built successfully!"

# Build all
all: $(CLIENT) $(SERVER)

# Clean temporary files and executables
clean:
	@echo "Cleaning up..."
	@rm -f $(CLIENT) $(SERVER)
	@echo "Cleanup complete."

# Help command
help:
	@echo "Makefile targets:"
	@echo "  all    - Build both the client and server executables."
	@echo "  clean  - Remove all built files."
	@echo "  help   - Show this help message."

# Phony targets
.PHONY: all clean help
