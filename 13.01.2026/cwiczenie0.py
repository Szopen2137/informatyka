def zakupy(c, m, z):
    
    laczna_waga = c * 2 + m * 5 + z * 12
    return laczna_waga <= 500

print(zakupy(4, 9, 12))      
print(zakupy(12, 34, 43)) 