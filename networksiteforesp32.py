import network 
import socket

wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect("#yourwifi", "#yourwifipassword")

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('', 80))
server.listen(5)

while True:
    conn, addr = server.accept()
    request = conn.recv(1024)
    
    response = """\
HTTP/1.1 200 OK
Content-Type: text/html

<!DOCTYPE html>
<html lang="ru">
<head><title>МЕОТЕСТАНЦИЯ</title></head>
<body>
<h1>ТЕМПЕРАТУРА 200 ГРАДУС</h1>
<h1>ВЛАЖНОСТЬ 0 ПРОЦЕНТОВ</h1>
</body>
</html>
"""
    conn.send(response)
    conn.clone()
