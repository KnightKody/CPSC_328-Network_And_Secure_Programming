all: server

server:
	cp Server.py fileserver
	cp Client.py fileclient

	chmod u+x fileserver
	chmod u+x fileclient

	dos2unix fileserver
	dos2unix fileclient

clean:
	rm fileserver
	rm fileclient
	rm -r __pycache__

submit:
	~schwesin/bin/submit cpsc328 project6

.PHONY: submit clean