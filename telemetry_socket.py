import psutil
import time
import json
import socket

HOST = "10.0.2.2"  # IP do host visto pelo QEMU
PORT = 9999        # Porta do servidor TCP

while True:
    # Coleta dados do sistema
    data = {
        "cpu": psutil.cpu_percent(),
        "mem": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage('/').percent
    }

    # Converte para JSON
    msg = json.dumps(data)

    try:
        # Cria socket TCP
        s = socket.socket()
        s.connect((HOST, PORT))
        s.send(msg.encode())
        s.close()
    except Exception as e:
        # Ignora erros de conexão
        pass

    time.sleep(5)