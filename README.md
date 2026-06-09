# Mon Script de Supervision Réseau (Python)

Bonjour ! C'est un petit projet perso que j'ai développé pour m'entraîner avant de rentrer en BTS (CIEL / SIO). 
Le but est d'automatiser la vérification des machines sur un réseau local sans avoir à tout pinguer à la main.

## Ce que fait le script :
1. Il prend une liste d'adresses IP.
2. Il fait un `ping` sur chaque machine pour voir si elle est active.
3. Si la machine répond, il teste si les ports 22 (SSH), 80 (HTTP) et 443 (HTTPS) sont ouverts.
4. Il génère un petit tableau récapitulatif dans un fichier `rapport_reseau.md`.

## Comment l'utiliser :
Il faut avoir Python 3 d'installé. 
Pour lancer le script, ouvrez un terminal dans le dossier et tapez :
```bash
python3 network_monitor.py