
import socket
import threading

HOST = "0.0.0.0"
PORT = 5050

clients = []

def handle_client(conn):
    while True:
        try:
            data = conn.recv(1024)
            if not data:
                break
            # broadcast to all others
            for c in clients:
                if c != conn:
                    c.sendall(data)
        except:
            break
    conn.close()
    clients.remove(conn)

def main():
    print("Servidor WAN TicTacToe arrancando...")
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind((HOST, PORT))
    s.listen()
    print(f"Escuchando en puerto {PORT}")
    while True:
        conn, addr = s.accept()
        print("Conectado:", addr)
        clients.append(conn)
        threading.Thread(target=handle_client, args=(conn,), daemon=True).start()

if __name__ == "__main__":
    main()
