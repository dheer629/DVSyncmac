"""Private key files: OpenSSH / PEM keys, and PuTTY .ppk files (versions 2 and 3, plain or with a passphrase).

paramiko does not read .ppk. The file is decrypted and checked here (its MAC covers the whole key) and handed over in
memory; nothing converted is written to disk."""
from __future__ import annotations

import base64
import hashlib
import hmac
import io
import os
import re
from pathlib import Path

MAX_KEY = 256 * 1024


class KeyFileError(Exception):
    pass


class PassphraseNeeded(KeyFileError):
    pass


class WrongPassphrase(PassphraseNeeded):
    pass


def _s(b: bytes) -> bytes:
    return len(b).to_bytes(4, "big") + b


def _fields(blob: bytes) -> list[bytes]:
    out, i = [], 0
    while i + 4 <= len(blob):
        n = int.from_bytes(blob[i:i + 4], "big")
        if i + 4 + n > len(blob):
            break                                  # random padding after the last field
        out.append(blob[i + 4:i + 4 + n])
        i += 4 + n
    return out


def is_ppk(data: bytes) -> bool:
    return data.lstrip(b"\xef\xbb\xbf \r\n").startswith(b"PuTTY-User-Key-File-")


def parse_ppk(data: bytes) -> dict:
    """Header fields and raw blobs of a .ppk file (no passphrase needed)."""
    lines = data.decode("utf-8-sig", "surrogateescape").strip().splitlines()
    h: dict = {}
    i = 0
    while i < len(lines):
        k, sep, v = lines[i].partition(":")
        v = v[1:] if v.startswith(" ") else v
        i += 1
        if not sep:
            continue
        if k in ("Public-Lines", "Private-Lines"):
            n = int(v)
            try:
                h[k] = base64.b64decode("".join(x.strip() for x in lines[i:i + n]), validate=True)
            except ValueError:
                raise KeyFileError("the PuTTY key file is damaged") from None
            i += n
        else:
            h[k] = v
    first = lines[0] if lines else ""
    m = re.match(r"PuTTY-User-Key-File-(\d+): (\S+)", first)
    if not m or "Public-Lines" not in h or "Private-Lines" not in h or "Private-MAC" not in h:
        raise KeyFileError("the PuTTY key file is damaged or incomplete")
    h["version"], h["alg"] = int(m[1]), m[2]
    if h["version"] not in (2, 3):
        raise KeyFileError(f"PuTTY key file version {h['version']} is not supported. Open it in PuTTYgen and save it again.")
    if h.get("Encryption") not in ("none", "aes256-cbc"):
        raise KeyFileError(f"unknown encryption in the PuTTY key file: {h.get('Encryption')}")
    return h


def _ppk_private(h: dict, passphrase: str) -> bytes:
    enc, priv = h["Encryption"] != "none", h["Private-Lines"]
    if enc and not passphrase:
        raise PassphraseNeeded("private key passphrase required")
    pw = passphrase.encode("utf-8") if enc else b""
    if h["version"] == 2:
        key = (hashlib.sha1(b"\0\0\0\0" + pw).digest() + hashlib.sha1(b"\0\0\0\1" + pw).digest())[:32]
        iv, mac_key, digest = bytes(16), hashlib.sha1(b"putty-private-key-file-mac-key" + pw).digest(), hashlib.sha1
    else:
        key = iv = mac_key = b""
        digest = hashlib.sha256
        if enc:
            from cryptography.hazmat.primitives.kdf import argon2
            kind = getattr(argon2, h.get("Key-Derivation", ""), None)
            if kind is None:
                raise KeyFileError(f"key derivation {h.get('Key-Derivation')} is not supported. In PuTTYgen choose Argon2id and save the key again.")
            mem, passes, lanes = int(h["Argon2-Memory"]), int(h["Argon2-Passes"]), int(h["Argon2-Parallelism"])
            if mem > 1 << 20 or passes > 1000:
                raise KeyFileError("the PuTTY key file asks for too much memory to unlock")
            d = kind(salt=bytes.fromhex(h["Argon2-Salt"]), length=80, iterations=passes, lanes=lanes, memory_cost=mem).derive(pw)
            key, iv, mac_key = d[:32], d[32:48], d[48:]
    if enc:
        from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        if len(priv) % 16:
            raise KeyFileError("the PuTTY key file is damaged")
        dec = Cipher(algorithms.AES(key), modes.CBC(iv)).decryptor()
        priv = dec.update(priv) + dec.finalize()
    signed = b"".join(_s(x) for x in (h["alg"].encode(), h["Encryption"].encode(),
                                      h.get("Comment", "").encode("utf-8", "surrogateescape"), h["Public-Lines"], priv))
    if not hmac.compare_digest(hmac.new(mac_key, signed, digest).hexdigest(), h["Private-MAC"].strip().lower()):
        raise WrongPassphrase("wrong passphrase for the private key") if enc else KeyFileError("the PuTTY key file is damaged (checksum does not match)")
    return priv


def _ppk_to_openssh(data: bytes, passphrase: str) -> tuple[str, str]:
    from cryptography.hazmat.primitives import serialization as ser
    from cryptography.hazmat.primitives.asymmetric import ec, ed25519, rsa
    h = parse_ppk(data)
    alg = h["alg"]
    if alg not in ("ssh-rsa", "ssh-ed25519") and not alg.startswith("ecdsa-sha2-nistp"):
        raise KeyFileError(f"key type {alg} is not supported. Use an Ed25519, RSA or ECDSA key.")
    pub, priv = _fields(h["Public-Lines"]), _fields(_ppk_private(h, passphrase))
    n = [int.from_bytes(x, "big") for x in priv]
    if alg == "ssh-rsa":
        e, mod = (int.from_bytes(x, "big") for x in pub[1:3])
        d, p, q, iqmp = n[:4]
        key = rsa.RSAPrivateNumbers(p, q, d, d % (p - 1), d % (q - 1), iqmp, rsa.RSAPublicNumbers(e, mod)).private_key()
    elif alg == "ssh-ed25519":
        key = ed25519.Ed25519PrivateKey.from_private_bytes(priv[0].ljust(32, b"\0")[:32])
    else:
        curve = {"nistp256": ec.SECP256R1, "nistp384": ec.SECP384R1, "nistp521": ec.SECP521R1}[pub[1].decode()]()
        key = ec.derive_private_key(n[0], curve)
    return alg, key.private_bytes(ser.Encoding.PEM, ser.PrivateFormat.OpenSSH, ser.NoEncryption()).decode()


def load_ppk(data: bytes, passphrase: str = ""):
    """A paramiko key from the bytes of a .ppk file."""
    import paramiko
    alg, pem = _ppk_to_openssh(data, passphrase or "")
    cls = {"ssh-rsa": paramiko.RSAKey, "ssh-ed25519": paramiko.Ed25519Key}.get(alg, paramiko.ECDSAKey)
    return cls.from_private_key(io.StringIO(pem))


def load(data: bytes, passphrase: str = ""):
    """Unlock any supported key file. Raises PassphraseNeeded / WrongPassphrase / KeyFileError."""
    if is_ppk(data):
        return load_ppk(data, passphrase)
    from cryptography.hazmat.primitives import serialization as ser
    fn = ser.load_ssh_private_key if b"OPENSSH PRIVATE" in data else ser.load_pem_private_key
    try:
        return fn(data, passphrase.encode() if passphrase else None)
    except TypeError:
        raise PassphraseNeeded("private key passphrase required") from None
    except ValueError:
        raise WrongPassphrase("wrong passphrase for the private key") from None


def describe(data: bytes) -> dict:
    """Type and protection of a key file, for the import dialog. Refuses files that are not private keys."""
    if is_ppk(data):
        h = parse_ppk(data)
        fp = base64.b64encode(hashlib.sha256(h["Public-Lines"]).digest()).decode().rstrip("=")
        return {"format": f"PuTTY .ppk v{h['version']}", "type": h["alg"], "encrypted": h["Encryption"] != "none", "fingerprint": "SHA256:" + fp}
    if not re.search(rb"-----BEGIN [A-Z ]*PRIVATE KEY-----", data):
        raise KeyFileError("this is not a private key file" + (" (it is the public half)" if re.match(rb"\s*(ssh-|ecdsa-|---- BEGIN SSH2 PUBLIC)", data) else ""))
    from cryptography.hazmat.primitives import serialization as ser
    enc = b"ENCRYPTED" in data
    try:
        (ser.load_ssh_private_key if b"OPENSSH PRIVATE" in data else ser.load_pem_private_key)(data, None)
    except TypeError:
        enc = True
    except ValueError as e:
        enc = enc or "password" in str(e).lower()
        if not enc:
            raise KeyFileError("the private key file is damaged") from None
    return {"format": "OpenSSH" if b"OPENSSH" in data else "PEM", "type": "", "encrypted": enc, "fingerprint": ""}


def store_key(root: Path, name: str, data: bytes) -> dict:
    """Copy an imported key into <data folder>/keys, readable only by this user. An existing different key is kept."""
    if len(data) > MAX_KEY:
        raise KeyFileError("this file is too large for a private key")
    info = describe(data)
    d = root / "keys"
    d.mkdir(parents=True, exist_ok=True)
    try:
        d.chmod(0o700)
    except OSError:
        pass
    p = Path(re.sub(r"[^\w.@ -]+", "_", name.replace("\\", "/").rsplit("/", 1)[-1]).strip(" .") or "key")
    n, target = 1, d / p.name
    while target.exists() and target.read_bytes() != data:
        n += 1
        target = d / f"{p.stem} {n}{p.suffix}"
    if not target.exists():
        with os.fdopen(os.open(target, os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_BINARY", 0), 0o600), "wb") as f:
            f.write(data)
    return dict(info, path=str(target))
