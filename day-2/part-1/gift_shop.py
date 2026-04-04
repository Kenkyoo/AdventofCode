with open("input.txt") as f:
    ids = f.read()

def gift_shop(ids):
    result = []
    rangos = ids.split(",")
    invalid_ids = []
    for r in rangos:
        inicio, fin = r.split("-")
    
        for i in range(int(inicio), int(fin) + 1):
            if len(str(i)) % 2 == 0:
                result.append(i)
    for x in result:
        y = str(x)
        z = len(y) // 2
        a = int(y[:z])
        b = int(y[z:])
        if a == b:
            invalid_ids.append(int(y))
    print(sum(invalid_ids))

gift_shop(ids)