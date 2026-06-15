import socket 

ip  = "" #Here you can put your VM IP

port = [22, 80,8080, 3030 ]
state = []
def connections(ip,port):
   
    for i in port:
        try:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

                s.settimeout(1)

                s.connect((ip,i))

                state.append(i)
                state.sort()   
                try:
                    banner =s.recv(65535).decode().strip()
                except:
                    pass
                s.close()
        except ConnectionError:
                pass
    return state,banner
connections(ip,port)
print(state)
def files():
    try:
        with open("open_ports.txt",mode="x") as f:
            for i in state:
                    f.write(f"{i}\n")
    except FileExistsError:
        with open("open_ports.txt",mode="a") as f:

            for i in state:
                good = dict(port=i,)
                f.write(f"{good}-{banner}\n")
files()
