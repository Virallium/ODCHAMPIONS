sx,sy= [int(i) for i in input("valeur de sx,sy:").split()]
dx,dy= [int(i) for i in input("valeur de dx,dy:").split()]

def pas(a,b,c,d):
    return abs(a-c) + abs(b-d)

print(pas(sx,sy,dx,dy))