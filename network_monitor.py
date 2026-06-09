# -*- coding: utf-8 -*-
import os
import sys
import socket
from datetime import datetime

# Liste des machines de mon réseau à tester
# TODO: passer ça dans un fichier de config plus tard
MACHINES = ["127.0.0.1", "192.168.1.1", "192.168.1.50", "8.8.8.8"]

# Les ports qu'on va scanner (SSH et Web)
PORTS_CRITIQUES = [22, 80, 443]

print("=== DEBUT DU SCRIPT DE SUPERVISION ===")
print(f"Date du scan : {datetime.now()}")
print("--------------------------------------")

# Dictionnaire pour stocker les résultats temporairement
resultats = {}

for ip in MACHINES:
    print(f"Test en cours pour l'IP : {ip}...")
    
    # Commande ping classique (marche surtout sur Linux/Mac)
    # On envoie un seul ping (-c 1)
    commande = f"ping -c 1 {ip} > /dev/null 2>&1"
    reponse = os.system(commande)
    
    if reponse == 0:
        print(f"-> {ip} répond au ping.")
        ports_ouverts = []
        
        # Si la machine répond, on regarde les ports
        for port in PORTS_CRITIQUES:
            # Création du socket pour tester la connexion TCP
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(1.0) # pour pas que ça bloque trop longtemps
            
            resultat_code = s.connect_ex((ip, port))
            if resultat_code == 0:
                ports_ouverts.append(port)
            s.close()
            
        resultats[ip] = {"status": "ONLINE", "ports": ports_ouverts}
    else:
        print(f"-> {ip} ne répond pas.")
        resultats[ip] = {"status": "OFFLINE", "ports": []}

print("\n--------------------------------------")
print("Génération du rapport Markdown...")

# Création du fichier de rapport
nom_fichier = "rapport_reseau.md"
with open(nom_fichier, "w", encoding="utf-8") as f:
    f.write(f"# Rapport de Supervision Réseau\n")
    f.write(f"Généré le : {datetime.now().strftime('%d/%m/%Y à %H:%M:%S')}\n\n")
    f.write("| Adresse IP | Statut | Ports Ouverts |\n")
    f.write("| --- | --- | --- |\n")
    
    for ip, infos in resultats.items():
        statut_visuel = "🟢 OK" if infos["status"] == "ONLINE" else "🔴 DOWN"
        ports_str = str(infos["ports"]).replace("[", "").replace("]", "")
        if not ports_str:
            ports_str = "Aucun"
        if infos["status"] == "OFFLINE":
            ports_str = "/"
            
        f.write(f"| {ip} | {statut_visuel} | {ports_str} |\n")

print(f"[OK] Fichier {nom_fichier} créé avec succès !")
print("=== FIN DU SCRIPT ===")