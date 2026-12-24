"""Encrypt each private/<trip>.json into trips/<trip>.enc.json so the public site never holds readable trip data.
AES-256-GCM with a key from PBKDF2-SHA256 (250,000 rounds) of the passcode in private/passcode.txt.
The app decrypts in the browser with the same passcode. Run after any edit:  python scripts/build.py"""
import base64, glob, json, os, secrets
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRIV, OUT = os.path.join(ROOT, "private"), os.path.join(ROOT, "trips")
ITER = 250_000
pw = open(os.path.join(PRIV, "passcode.txt"), encoding="utf-8").read().strip()
b64 = lambda b: base64.b64encode(b).decode()
index = []
for path in sorted(glob.glob(os.path.join(PRIV, "*.json"))):
    data = json.load(open(path, encoding="utf-8"))  # validates JSON
    salt, iv = secrets.token_bytes(16), secrets.token_bytes(12)
    key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=ITER).derive(pw.encode())
    ct = AESGCM(key).encrypt(iv, json.dumps(data, ensure_ascii=False, separators=(",", ":")).encode(), None)
    name = os.path.splitext(os.path.basename(path))[0]
    json.dump({"v": 1, "iter": ITER, "salt": b64(salt), "iv": b64(iv), "ct": b64(ct)}, open(os.path.join(OUT, name + ".enc.json"), "w"))
    index.append(name)
    print("encrypted", name)
json.dump({"trips": index}, open(os.path.join(OUT, "index.json"), "w"))
