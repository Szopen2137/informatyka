def zakupy(x, ile):
    najlepsza = None

    for a in range(ile + 1):
        for b in range(ile + 1):
            for c in range(ile + 1):
                if 12 * a + 5 * b + 2 * c == x:
                    razem = a + b + c
                    if najlepsza is None or razem < najlepsza:
                        najlepsza = razem

    return najlepsza if najlepsza is not None else -1


print(zakupy(127, 9))  
print(zakupy(127, 12))  