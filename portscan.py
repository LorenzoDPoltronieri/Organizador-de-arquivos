import socket as s
from sys import argv, exit

portas_abertas = []

def port_scan(host, porta_inicial, porta_final):
    print(f"Escaniando o Alvo {host}")

    for porta in range(porta_inicial, porta_final + 1):
        sock = s.socket(s.AF_INET, s.SOCK_STREAM)

        sock.settimeout(1)
        resultado = sock.connect_ex((host, porta))

        if resultado == 0:
            portas_abertas.append(porta)


if __name__ == "__main__":
    host = argv[1]
    porta_inicial = int(argv[2])
    porta_final = int(argv[3])
    port_scan(host, porta_inicial, porta_final)