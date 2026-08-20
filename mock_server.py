# mock_server.py
import socket
import time
import random
import os

SERVER_HOST = "0.0.0.0"
SERVER_PORT = 9999

def generate_mock_environment():
    # Automatically seed a simulated Yahoo Finance CSV layout locally to test FILE ingestion
    if not os.path.exists("source_data"):
        os.makedirs("source_data")
        
    with open("source_data/yahoo_spy_dump.csv", "w") as f:
        f.write("Date,Open,High,Low,Close,Adj Close,Volume\n")
        f.write("2020-02-18,336.5,338.1,335.0,337.0,337.0,45000000\n")
        f.write("2020-02-19,337.8,339.0,337.1,338.6,338.6,48000000\n")
        f.write("2020-02-20,337.7,338.4,333.5,336.9,336.9,51000000\n")
        f.write("2020-02-21,335.4,335.8,332.5,333.4,333.4,65000000\n")
        f.write("2020-02-24,323.1,324.5,321.4,322.4,322.4,98000000\n")

    # Spin up continuous TCP Streaming Socket Interface
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((SERVER_HOST, SERVER_PORT))
    server.listen(1)
    
    print(f"📡 Mock Exchange Server listening on port {SERVER_PORT}...")
    try:
        while True:
            conn, addr = server.accept()
            iteration = 0
            while True:
                payload = ""
                for _ in range(100):
                    iteration += 1
                    price = round(150.0 + (iteration % 30) * 0.15 + random.uniform(-0.02, 0.02), 2)
                    payload += f"BTCUSD,{price},10\n"
                try:
                    conn.sendall(payload.encode('utf-8'))
                    time.sleep(0.1)
                except (ConnectionResetError, BrokenPipeError):
                    break
            conn.close()
    except KeyboardInterrupt:
        server.close()

if __name__ == "__main__":
    generate_mock_environment()
