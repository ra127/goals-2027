#!/usr/bin/env python3
"""Build the locked index.html from the plain page, which is kept outside this repo.

The page is encrypted with a fresh AES-256-GCM key, wrapped with the goals page's own
public key (tools/goals-keys.json). Needs no secret. Usage: python3 tools/lock.py <plain page.html>
"""
import base64, json, os, sys
from pathlib import Path
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

root = Path(__file__).resolve().parent.parent
inv = json.loads((root / "tools/keys.json").read_text())
gk = json.loads((root / "tools/goals-keys.json").read_text())
page = Path(sys.argv[1]).read_bytes()
pub = serialization.load_der_public_key(base64.b64decode(gk["pub"]))
aes, iv = AESGCM.generate_key(bit_length=256), os.urandom(12)
b = lambda x: base64.b64encode(x).decode()
blob = {"v": 1, "ek": b(pub.encrypt(aes, padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None))),
        "iv": b(iv), "ct": b(AESGCM(aes).encrypt(iv, page, None))}
j = lambda o: json.dumps(o, separators=(",", ":"))
gate = (root / "tools/gate.html").read_text()
out = gate.replace("/*IK*/null", j(inv)).replace("/*GK*/null", j(gk)).replace("/*BLOB*/null", j(blob))
(root / "index.html").write_text(out)
print("wrote index.html", len(out), "bytes")
