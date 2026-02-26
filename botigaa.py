"""
Gestió de preus de la botiga.
Calcula el preu final amb impostos, descomptes i promocions
"""

# Magic numbers: substituim els valors a constants.
descompte_roba = 0.90 # 10% de descompte per liquidació d'estoc
recarrec_electronica = 1.15 # 15% d'impost per productes tecnològics
xec_jove = 5.0 # Bonificació governmental per a joves
edat_limit_xec = 18 # l'edat maxima per a la bonificacio


# Extract Method: afegim els descomptes a una nova funcio
def obtenir_preu(tipus):
    """
    Retorna el factor de multiplicació segons el tipus de producte.
    
    Args:
        tipus (str): La categoria del producte ("ROBA", "ELECTRONICA", etc.)
    
    Returns:
        float: El factor per multiplicar el preu (ex: 0.90 per descompte).
    """
    if tipus == "ROBA":
        return descompte_roba
    elif tipus == "ELECTRONICA":
        return recarrec_electronica
    else:
        return 1.0 # sense canvis de preu per defecte

# Canviem els noms
def calcular_preu(preu, tipus, edat):
    """
    Calcula el preu final aplicant les regles de negoci.
    """
    factor = obtenir_preu(tipus)
    preu_final = preu * factor

    # Apliquem el xec jove només si es menor d'edat
    if edat < edat_limit_xec:
        preu_final -= xec_jove
    
    # Assegurem que el preu no sigui negatiu
    if preu_final < 0:
        preu_final = 0
    
    print("El total es:")
    print(preu_final)

# Execució de provas
calcular_preu(100, "ROBA", 15)
calcular_preu(200, "ELECTRONICA", 40)