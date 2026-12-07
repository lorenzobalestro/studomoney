"""Servidor do Estudio (usado pela janela Electron). Sai sozinho se a janela sumir e nada estiver montando."""
import time
import servidor

import sys
srv = servidor.iniciar(8765)
inicio = time.time()
while True:
    time.sleep(4)
    if servidor.precisa_reiniciar():
        servidor.reiniciar(srv, sys.argv)
    if time.time() - max(servidor.ultimo_ping[0], inicio) > 120 and not servidor.ocupado():
        break
