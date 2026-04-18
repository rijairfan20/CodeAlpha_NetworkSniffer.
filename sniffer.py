import socket

print("Sniffing started...")

try:
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    print("Your IP Address:", s.getsockname()[0])
    s.close()
    print("Basic network info captured successfully.")
except Exception as e:
    print("Error:", e)