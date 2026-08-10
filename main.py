from fichier import moyenne, maximum, minimum, ecart,somme

if __name__ == "__main__":
    donnees = [4, 8, 15, 16, 23, 42]

    print("Données:", donnees)
    print("Moyenne:", moyenne(donnees))
    print("Max:", maximum(donnees))
    print("Min:", minimum(donnees))
    print("Écart (max - min):", ecart(donnees))
    print ("la somme est:",somme(donnees))