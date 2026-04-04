with open("input.txt") as f:
    ids = f.read()

def gift_shop(ids):
    result = []
    rangos = ids.split(",")
    invalid_ids = []
    for r in rangos:
        inicio, fin = r.split("-")
    
        for i in range(int(inicio), int(fin) + 1):
            y = str(i)
            z_mitad = len(y) // 2
            
            if len(y) % 2 == 0 and y[:z_mitad] == y[z_mitad:]:
                invalid_ids.append(i)
            
            elif len(y) >= 3 and len(set(y)) == 1:
                invalid_ids.append(i)
            
            else:
                for n in range(1, z_mitad + 1):
                    if len(y) % n == 0 and y[:n] * (len(y) // n) == y:
                        invalid_ids.append(i)
                        break
                        
    print(sum(invalid_ids))

gift_shop(ids)