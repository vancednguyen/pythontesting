from socket import *
import base64

msg = "\r\nI love computer networks!"
endmsg = "\r\n.\r\n"

# Mailtrap SMTP server
mailserver = ("sandbox.smtp.mailtrap.io", 2525)

# Your Mailtrap credentials
username = "0f1d696f5f3c24"
password = "de14815e6a5fdd"

# Create socket and connect
clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect(mailserver)

recv = clientSocket.recv(1024).decode()
print(recv)

# Send EHLO
ehloCommand = "EHLO Alice\r\n"
clientSocket.send(ehloCommand.encode())
print(clientSocket.recv(1024).decode())

# AUTH LOGIN
clientSocket.send("AUTH LOGIN\r\n".encode())
print(clientSocket.recv(1024).decode())

# Send username (base64)
clientSocket.send(base64.b64encode(username.encode()) + b"\r\n")
print(clientSocket.recv(1024).decode())

# Send password (base64)
clientSocket.send(base64.b64encode(password.encode()) + b"\r\n")
print(clientSocket.recv(1024).decode())

# MAIL FROM
clientSocket.send(b"MAIL FROM:<test@mailtrap.io>\r\n")
print(clientSocket.recv(1024).decode())

# RCPT TO
clientSocket.send(b"RCPT TO:<receiver@mailtrap.io>\r\n")
print(clientSocket.recv(1024).decode())

# DATA
clientSocket.send(b"DATA\r\n")
print(clientSocket.recv(1024).decode())

# Message
clientSocket.send(msg.encode())
clientSocket.send(endmsg.encode())
print(clientSocket.recv(1024).decode())

# QUIT
clientSocket.send(b"QUIT\r\n")
print(clientSocket.recv(1024).decode())

clientSocket.close()
