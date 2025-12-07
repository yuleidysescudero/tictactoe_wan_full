
import socket
import threading
from tkinter import *

IP_SERVIDOR = "REEMPLAZAR_IP"
PORT = 5050

jugadas = [[[0]*4 for _ in range(4)] for _ in range(4)]
botones = []
X=Y=Z=jugador=g=0
turno_local = True

def recibir():
    global turno_local
    while True:
        data = sock.recv(1024).decode()
        if not data:
            break
        partes = data.split("|")
        if partes[0] == "MOV":
            i = int(partes[1])
            simbolo = partes[2]
            aplicar_jugada_remota(i, simbolo)
            turno_local = True

def enviar_jugada(i, simbolo):
    msg = f"MOV|{i}|{simbolo}"
    sock.sendall(msg.encode())

def botonClick(i):
    global jugador, turno_local
    if not turno_local:
        return
    Z=i//16
    y=i%16
    Y=y//4
    X=y%4
    simbolo = "X" if jugador==0 else "O"
    jugadas[Z][Y][X] = -1 if jugador==0 else 1
    botones[i].config(text=simbolo)
    enviar_jugada(i, simbolo)
    jugador = 1-jugador
    turno_local = False

def aplicar_jugada_remota(i, simbolo):
    Z=i//16
    y=i%16
    Y=y//4
    X=y%4
    jugadas[Z][Y][X] = -1 if simbolo=="X" else 1
    botones[i].config(text=simbolo)

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect((IP_SERVIDOR, PORT))

root = Tk()
root.title("TicTacToe WAN")

for i in range(64):
    b = Button(root, text=" ", width=5, height=2, command=lambda i=i: botonClick(i))
    botones.append(b)

c=0
for z in range(3,-1,-1):
    for y in range(4):
        for x in range(4):
            botones[c].grid(row=y+z*4, column=x+(3-z)*4)
            c+=1

threading.Thread(target=recibir, daemon=True).start()

root.mainloop()
