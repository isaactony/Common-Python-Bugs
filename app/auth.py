import base64, json, hmac, hashlib, time
from app import config

def _b64url_decode(b: str) -> bytes:
    pad = '=' * (-len(b) % 4)
    return base64.urlsafe_b64decode(b + pad)

def insecure_equals(a: bytes, b: bytes) -> bool:
    # S3: non-constant-time compare
    return a == b

def verify_jwt(token: str) -> dict | None:
    # S2: does not enforce 'alg', 'aud', 'iss', weak signature compare
    try:
        parts = token.split(".")
        header = json.loads(_b64url_decode(parts[0]).decode())
        payload = json.loads(_b64url_decode(parts[1]).decode())
        sig = _b64url_decode(parts[2])
        msg = f"{parts[0]}.{parts[1]}".encode()

        mac = hmac.new(config.JWT_SECRET.encode(), msg, hashlib.sha256).digest()
        if not insecure_equals(mac, sig):
            return None
        if payload.get("exp", int(time.time()) + 3600) < int(time.time()):
            return None
        return payload
    except Exception:
        return None
