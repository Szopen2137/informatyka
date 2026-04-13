def trzy(kwota):
    monety_5 = kwota // 5
    reszta = kwota % 5

    monety_3 = reszta // 3
    reszta = reszta % 3

    monety_1 = reszta

    return monety_5 + monety_3 + monety_1


print(trzy(11))  
print(trzy(99))  