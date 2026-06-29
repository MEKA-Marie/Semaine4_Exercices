# Initialisation des accumulateurs
total_suspects = 0
total_confirmes = 0
total_deces = 0
total_actifs = 0

zones_vertes = 0
zones_jaunes = 0
zones_oranges = 0
zones_rouges = 0

nb_districts = 9

print("=== SURVEILLANCE EPIDEMIQUE MPOX - CONGO 2025 ===")

for i in range(1, nb_districts + 1):
    print("--- District", i, "---")

    nom_district = input("Nom du district : ")
    suspects = int(input("Cas suspects : "))
    confirmes = int(input("Cas confirmes : "))
    deces = int(input("Deces : "))

    # TODO 1 : cas actifs
    cas_actifs = confirmes - deces

    # TODO 2 : létalité
    if confirmes > 0:
        letalite = (deces / confirmes) * 100
    else:
        letalite = 0

    # Détermination du niveau d’alerte
    if confirmes >= 10:
        alerte = "ROUGE"
        zones_rouges += 1   # TODO 3
    elif confirmes >= 5:
        alerte = "ORANGE"
        zones_oranges += 1  # TODO 4
    elif confirmes >= 2:
        alerte = "JAUNE"
        zones_jaunes += 1   # TODO 5
    else:
        alerte = "VERT"
        zones_vertes += 1

    # Mise à jour des totaux
    total_suspects += suspects
    total_confirmes += confirmes   # TODO 6
    total_deces += deces           # TODO 7
    total_actifs += cas_actifs     # TODO 8

    # Affichage district
    print("Nom du district :", nom_district)
    print("Cas suspects :", suspects)
    print("Cas confirmes :", confirmes)
    print("Deces :", deces)
    print("Alerte :", alerte)
    print("Actifs :", cas_actifs)
    print("Letalite :", round(letalite, 1), "%")
    print()

# Rapport national
print("=== RAPPORT NATIONAL MPOX 2025 ===")
print("Districts analyses :", nb_districts)
print("Total suspects :", total_suspects)
print("Total confirmes :", total_confirmes)
print("Total deces :", total_deces)
print("Total cas actifs :", total_actifs)
print("Zones VERTES :", zones_vertes)
print("Zones JAUNES :", zones_jaunes)
print("Zones ORANGES :", zones_oranges)
print("Zones ROUGES :", zones_rouges)
print("=======================================")
