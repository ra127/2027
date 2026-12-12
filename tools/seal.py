#!/usr/bin/env python3
"""Encrypt Rabah's personal position settings for the public site.

Reads a JSON file kept outside the repo (never committed) and writes docs/personal.enc.json,
encrypted the same way as data.enc.json: a fresh AES-256-GCM key, wrapped with the RSA-OAEP
public key in docs/keys.json. Only the passphrase can open it. The weekly refresh never
touches this file.
Usage: python3 tools/seal.py <file.json> docs [name]   (name defaults to "personal")
personal fields: avg_price, goal_price, sell_target, held_from (YYYY-MM-DD).
"""
import base64, json, os, sys
from pathlib import Path
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

src, site_dir = Path(sys.argv[1]), Path(sys.argv[2])
name = sys.argv[3] if len(sys.argv) > 3 else "personal"
payload = json.loads(src.read_text())
keys = json.loads((site_dir / "keys.json").read_text())
pub = serialization.load_der_public_key(base64.b64decode(keys["pub"]))
aes = AESGCM.generate_key(bit_length=256)
iv = os.urandom(12)
ct = AESGCM(aes).encrypt(iv, json.dumps(payload, separators=(",", ":")).encode(), None)
ek = pub.encrypt(aes, padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None))
b = lambda x: base64.b64encode(x).decode()
(site_dir / f"{name}.enc.json").write_text(json.dumps({"v": 1, "ek": b(ek), "iv": b(iv), "ct": b(ct)}))
print("wrote", site_dir / f"{name}.enc.json")
