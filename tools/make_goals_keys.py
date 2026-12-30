#!/usr/bin/env python3
"""Make the goals page's own key pair (run once; running again locks out existing data).

Writes tools/goals-keys.json: the public key, and the private key encrypted so that only
the Investments passphrase can open it (via the Investments public key in tools/keys.json).
Huriyat's passphrase gets its own copy later, made in the browser by the setup screen,
so her passphrase opens only this page. The private key is never written in plain form.
Usage: python3 tools/make_goals_keys.py [keys.json] [out.json]
"""
import base64, json, os, sys
from pathlib import Path
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

root = Path(__file__).resolve().parent
inv = json.loads(Path(sys.argv[1] if len(sys.argv) > 1 else root / "keys.json").read_text())
out = Path(sys.argv[2] if len(sys.argv) > 2 else root / "goals-keys.json")
g = rsa.generate_private_key(public_exponent=65537, key_size=3072)
pub = g.public_key().public_bytes(serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo)
pk = g.private_bytes(serialization.Encoding.DER, serialization.PrivateFormat.PKCS8, serialization.NoEncryption())
aes, iv = AESGCM.generate_key(bit_length=256), os.urandom(12)
ipub = serialization.load_der_public_key(base64.b64decode(inv["pub"]))
ek = ipub.encrypt(aes, padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None))
b = lambda x: base64.b64encode(x).decode()
out.write_text(json.dumps({"v": 1, "pub": b(pub), "rabah": {"ek": b(ek), "iv": b(iv), "ct": b(AESGCM(aes).encrypt(iv, pk, None))}}))
print("wrote", out)
