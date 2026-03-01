import math

def area(r):
    return math.pi * r * r

def vol(r):
    return (4/3) * math.pi * r ** 3

def desc(r):
    a = area(r)
    v = vol(r)
    print(f"r={r} a={a:.2f} v={v:.2f}")

desc(5)
desc(10)