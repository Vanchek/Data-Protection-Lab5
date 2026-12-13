import hashlib


def crack(hash: str) -> str:
    target_hash = hash.lower()
    for pin_num in range(100000):
        pin_str = f"{pin_num:05d}"
        current_hash = hashlib.md5(pin_str.encode("utf-8")).hexdigest()
        if current_hash == target_hash:
            return pin_str
    return ""


