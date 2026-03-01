def f(l):
    r = []
    for i in range(len(l)):
        if l[i] % 2 == 0:
            r.append(l[i] * l[i])
    x = 0
    for i in range(len(r)):
        x = x + r[i]
    return x

data = [1,2,3,4,5,6,7,8,9,10]
print(f(data))