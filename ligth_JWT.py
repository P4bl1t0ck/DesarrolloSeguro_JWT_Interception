#!/usr/bin/env python3
"""
jwt_bruteforce_hs256.py
Versión ligera para brute-force de JWT HS256 usando una wordlist local.
Uso: python3 jwt_bruteforce_hs256.py <token> <wordlist.txt>
"""

import sys
import hmac
import hashlib
import base64
import json
from typing import Tuple


def b64url_decode(data: str) -> bytes:
    # Añadir padding si falta
    padding = '=' * ((4 - len(data) % 4) % 4)
    return base64.urlsafe_b64decode(data + padding)


def b64url_encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode('utf-8').rstrip('=')


def split_jwt(token: str) -> Tuple[str, str, str]:
    parts = token.split('.')
    if len(parts) != 3:
        raise ValueError("Token no tiene 3 partes separadas por puntos.")
    return parts[0], parts[1], parts[2]


def header_alg_is_hs256(header_b64: str) -> bool:
    try:
        header = json.loads(b64url_decode(header_b64))
        alg = header.get("alg", "").upper()
        return alg == "HS256"
    except Exception:
        return False


def verify_with_secret(header_b64: str, payload_b64: str, signature_b64: str, secret: str) -> bool:
    signing_input = f"{header_b64}.{payload_b64}".encode('utf-8')
    mac = hmac.new(secret.encode('utf-8'), signing_input, hashlib.sha256).digest()
    mac_b64 = b64url_encode(mac)
    return hmac.compare_digest(mac_b64, signature_b64)


def decode_payload(payload_b64: str) -> dict:
    data = b64url_decode(payload_b64)
    try:
        return json.loads(data)
    except Exception:
        return {"raw": data.decode('utf-8', errors='replace')}


def main():
    if len(sys.argv) != 3:
        print("Uso: python3 jwt_bruteforce_hs256.py <token> <wordlist.txt>")
        sys.exit(1)

    token = sys.argv[1].strip()
    wordlist_file = sys.argv[2]

    try:
        header_b64, payload_b64, signature_b64 = split_jwt(token)
    except ValueError as e:
        print("Token inválido:", e)
        sys.exit(1)

    if not header_alg_is_hs256(header_b64):
        print("Advertencia: El header no indica HS256. Este script está diseñado para HS256.")
        # continuar de todas formas por si el profe colocó header confuso

    try:
        with open(wordlist_file, 'r', encoding='utf-8') as f:
            words = [w.strip() for w in f if w.strip()]
    except FileNotFoundError:
        print("No se encontró la wordlist:", wordlist_file)
        sys.exit(1)

    print(f"[+] Probando {len(words)} claves en búsqueda de la secret... (HS256)")

    for idx, secret in enumerate(words, start=1):
        try:
            if verify_with_secret(header_b64, payload_b64, signature_b64, secret):
                print("\n=== CLAVE ENCONTRADA ===")
                print("Secret:", secret)
                payload = decode_payload(payload_b64)
                print("Payload decodificado:")
                print(json.dumps(payload, indent=2, ensure_ascii=False))
                print("=========================")
                return 0
        except Exception as e:
            # No mostrar errores por cada intento para mantener el script limpio
            pass

        # Progreso mínimo cada N intentos (ajusta N según prefieras)
        if idx % 500 == 0:
            print(f"[+] Intentos: {idx}")

    print("[-] No se encontró la clave en la wordlist proporcionada.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
