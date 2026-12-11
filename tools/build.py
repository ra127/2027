#!/usr/bin/env python3
"""Encrypt the dashboard data for the public site.

Reads data/*.json (never committed) and docs/keys.json (public key + passphrase-wrapped
private key). Writes docs/data.enc.json: a fresh AES-256-GCM key encrypts the data, and
that key is wrapped with the RSA-OAEP public key. No passphrase or secret is needed here.
Usage: python3 tools/build.py data docs
"""
import base64, json, os, sys
from pathlib import Path
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

data_dir, site_dir = Path(sys.argv[1]), Path(sys.argv[2])
names = ["crypto_assets", "crypto_signals", "avgo_levels", "avgo_stats", "avgo_watch", "preipo", "platforms"]
payload = json.loads((data_dir / "meta.json").read_text())
for n in names:
    payload[n] = json.loads((data_dir / f"{n}.json").read_text())
if (data_dir / "avgo_analysts.json").exists():  # optional: per-analyst price targets
    payload["avgo_analysts"] = json.loads((data_dir / "avgo_analysts.json").read_text())

keys = json.loads((site_dir / "keys.json").read_text())
pub = serialization.load_der_public_key(base64.b64decode(keys["pub"]))
aes = AESGCM.generate_key(bit_length=256)
iv = os.urandom(12)
ct = AESGCM(aes).encrypt(iv, json.dumps(payload, separators=(",", ":")).encode(), None)
ek = pub.encrypt(aes, padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None))
b = lambda x: base64.b64encode(x).decode()
(site_dir / "data.enc.json").write_text(json.dumps({"v": 1, "ek": b(ek), "iv": b(iv), "ct": b(ct)}))
print("wrote", site_dir / "data.enc.json", len(ct), "bytes")
