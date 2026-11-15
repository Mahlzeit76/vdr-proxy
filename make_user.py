#!/usr/bin/env python3
import os
import hashlib
import json
import getpass

def main():
    print("=== VDR Proxy: Benutzer-Hash Generierung ===")
    
    # Benutzername interaktiv abfragen
    username = input("Benutzername: ").strip()
    if not username:
        print("Fehler: Benutzername darf nicht leer sein.")
        return
    
    # Passwort sicher interaktiv abfragen (ohne Anzeige im Terminal)
    password = getpass.getpass("Passwort: ")
    password_confirm = getpass.getpass("Passwort bestätigen: ")
    
    if password != password_confirm:
        print("Fehler: Die Passwörter stimmen nicht überein.")
        return
    
    # Sicheres Salt (16 Bytes) generieren und in Hex wandeln
    salt = os.urandom(16).hex()
    
    # Passwort mit PBKDF2-HMAC-SHA256 hashen (100.000 Iterationen)
    pwd_hash = hashlib.pbkdf2_hmac(
        'sha256', 
        password.encode('utf-8'), 
        bytes.fromhex(salt), 
        100000
    ).hex()
    
    # JSON-Struktur für diesen Benutzer ausgeben
    user_entry = {
        username: {
            "salt": salt,
            "hash": pwd_hash
        }
    }
    
    print("\n--- Generierter JSON-Eintrag (für deine users.json) ---")
    print(json.dumps(user_entry, indent=4))
    print("-------------------------------------------------------")

if __name__ == '__main__':
    main()