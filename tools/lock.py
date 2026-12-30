#!/usr/bin/env python3
"""Build the locked index.html from the plain page, which is kept outside this repo.

The page is encrypted with a fresh AES-256-GCM key, which is wrapped with the RSA-OAEP
public key in tools/keys.json (the same keys as the Investments dashboard in ra127/2027,
so the same passphrase opens both). Needs no secret. Usage: python3 tools/lock.py <plain page.html>
"""
import base64, json, os, sys
from pathlib import Path
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

root = Path(__file__).resolve().parent.parent
keys = json.loads((root / "tools/keys.json").read_text())
page = Path(sys.argv[1]).read_bytes()
pub = serialization.load_der_public_key(base64.b64decode(keys["pub"]))
aes, iv = AESGCM.generate_key(bit_length=256), os.urandom(12)
b = lambda x: base64.b64encode(x).decode()
blob = {"v": 1, "ek": b(pub.encrypt(aes, padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None))),
        "iv": b(iv), "ct": b(AESGCM(aes).encrypt(iv, page, None))}
gate = (root / "tools/gate.html").read_text()
out = gate.replace("/*KEYS*/null", json.dumps(keys, separators=(",", ":"))).replace("/*BLOB*/null", json.dumps(blob, separators=(",", ":")))
(root / "index.html").write_text(out)
print("wrote index.html", len(out), "bytes")
