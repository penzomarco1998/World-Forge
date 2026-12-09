import socket,struct,sys,time
def pkt(s,i,t,b):
    d=struct.pack('<ii',i,t)+b.encode()+b'\0\0'; s.sendall(struct.pack('<i',len(d))+d)
def rd(s):
    n=struct.unpack('<i',s.recv(4))[0]; d=b''
    while len(d)<n: d+=s.recv(n-len(d))
    return d[8:-2].decode('utf-8','replace')
s=socket.create_connection(('127.0.0.1',25575)); pkt(s,1,3,'wf'); rd(s)
for c in sys.argv[1:]:
    pkt(s,2,2,c); print(rd(s))
