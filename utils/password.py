import hashlib


def hash_password(password):
    """
    Returns SHA-256 hash of the password.
    """
    return hashlib.sha256(password.encode()).hexdigest()


def verify_password(password, hashed_password):
    """
    Verifies whether the password matches the stored hash.
    """
    return hash_password(password) == hashed_password