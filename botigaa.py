# Magic numbers: substituim els valors a constants.
descompte_roba = 0.90
recarrec_electronica = 1.15
xec_jove = 5.0
edat_limit_xec = 18


# Extract Method: afegim els descomptes a una nova funcio
def obtenir_preu(tipus):
    if tipus == "ROBA":
        return descompte_roba
    elif tipus == "ELECTRONICA":
        return recarrec_electronica
    else:
        return 1.0

# Canviem els noms
def calcular_preu(preu, tipus, edat):

    factor = obtenir_preu(tipus)
    preu_final = preu * factor

    if edat < edat_limit_xec:
        preu_final -= xec_jove
    
    if preu_final < 0:
        preu_final = 0
    
    print("El total es:")
    print(preu_final)

calcular_preu(100, "ROBA", 15)
calcular_preu(200, "ELECTRONICA", 40)