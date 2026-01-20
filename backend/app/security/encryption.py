"""
Field-level encryption for sensitive data at rest.

Uses Fernet symmetric encryption for encrypting sensitive fields
like bank account numbers, SSNs, etc. before storing in database.
"""

from cryptography.fernet import Fernet, InvalidToken
from typing import Optional
import base64
import hashlib

from app.config import settings


def _get_fernet() -> Fernet:
    """Get Fernet instance with the encryption key."""
    # Ensure key is 32 bytes for Fernet
    key = settings.encryption_key.encode()
    if len(key) < 32:
        # Pad with hash if too short
        key = hashlib.sha256(key).digest()
    elif len(key) > 32:
        key = key[:32]
    
    # Fernet requires base64-encoded 32-byte key
    fernet_key = base64.urlsafe_b64encode(key)
    return Fernet(fernet_key)


def encrypt_field(value: str) -> str:
    """
    Encrypt a string value for storage.
    
    Args:
        value: Plain text value to encrypt
        
    Returns:
        Base64-encoded encrypted string
        
    Example:
        encrypted = encrypt_field("1234567890")
        # Store encrypted in database
    """
    if not value:
        return value
    
    fernet = _get_fernet()
    encrypted = fernet.encrypt(value.encode())
    return encrypted.decode()


def decrypt_field(encrypted_value: str) -> Optional[str]:
    """
    Decrypt an encrypted string value.
    
    Args:
        encrypted_value: Base64-encoded encrypted string
        
    Returns:
        Decrypted plain text, or None if decryption fails
        
    Example:
        decrypted = decrypt_field(stored_encrypted_value)
    """
    if not encrypted_value:
        return encrypted_value
    
    try:
        fernet = _get_fernet()
        decrypted = fernet.decrypt(encrypted_value.encode())
        return decrypted.decode()
    except InvalidToken:
        # Decryption failed - possibly wrong key or corrupted data
        return None


def hash_for_lookup(value: str) -> str:
    """
    Create a searchable hash of a value.
    
    Use this when you need to look up encrypted fields by value.
    Store the hash alongside the encrypted value.
    
    Args:
        value: Plain text value to hash
        
    Returns:
        SHA-256 hash (first 32 chars for reasonable length)
        
    Example:
        # When storing:
        encrypted = encrypt_field(ssn)
        ssn_hash = hash_for_lookup(ssn)
        # Store both encrypted and hash
        
        # When looking up:
        search_hash = hash_for_lookup(search_ssn)
        # Query: WHERE ssn_hash = search_hash
    """
    if not value:
        return ""
    
    # Add app-specific salt to prevent rainbow table attacks
    salted = f"{settings.secret_key}:{value}"
    return hashlib.sha256(salted.encode()).hexdigest()[:32]


class EncryptedField:
    """
    Descriptor for automatic encryption/decryption of model fields.
    
    Usage in SQLAlchemy models:
        class User(Base):
            _ssn_encrypted = Column(String)
            ssn = EncryptedField("_ssn_encrypted")
    """
    
    def __init__(self, storage_field: str):
        self.storage_field = storage_field
    
    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        encrypted = getattr(obj, self.storage_field, None)
        if encrypted:
            return decrypt_field(encrypted)
        return None
    
    def __set__(self, obj, value):
        if value:
            encrypted = encrypt_field(value)
            setattr(obj, self.storage_field, encrypted)
        else:
            setattr(obj, self.storage_field, None)
