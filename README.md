# ELEC-H550-Embedded-System-Security-Project-2026-2027

PoC StrandHogg 1 & 2 sur Android, avec un serveur de capture Python et les logs `logcat` associés.

## Structure du dépôt

- [`SecureBank/`](SecureBank/) — application Android "légitime" ciblée par les attaques (projet Android Studio autonome).
- [`strandhogg_1_attacker/`](strandhogg_1_attacker/) — application attaquante pour la faille StrandHogg 1 (projet Android Studio autonome).
- [`strandhogg_2_attacker/`](strandhogg_2_attacker/) — application attaquante pour la faille StrandHogg 2 (projet Android Studio autonome).
- [`capture_server/`](capture_server/) — petit serveur HTTP Python (`server.py`) qui reçoit et affiche les identifiants/images exfiltrés par les PoC.
- [`logcat_captures/`](logcat_captures/) — dumps `logcat` illustrant le déroulement des attaques.

## Lancer les projets Android

Chaque dossier (`SecureBank/`, `strandhogg_1_attacker/`, `strandhogg_2_attacker/`) est un projet Gradle/Android Studio **indépendant** à la racine du dépôt :

1. Dans Android Studio : `File > Open...` puis sélectionner le dossier du projet voulu (ex. `SecureBank/`), chacun s'ouvre et se lance séparément.
2. Laisser Gradle synchroniser (le wrapper Gradle est inclus dans chaque projet).
3. Lancer l'app ciblée (`SecureBank`) sur l'émulateur/appareil, puis l'app attaquante correspondante (`strandhogg_1_attacker` ou `strandhogg_2_attacker`).

## Lancer le serveur de capture

```bash
cd capture_server
python server.py
```

Le serveur écoute sur `http://127.0.0.1:8080` et affiche les captures reçues sur `/` (POST sur `/capture`).
