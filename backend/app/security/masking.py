"""
Data Masking Engine for PII/Sensitive Data Protection.

This module ensures sensitive data is NEVER sent to the LLM.
All data is masked with tokens, and the mapping is stored temporarily
to unmask the response if needed.

CRITICAL: This is the privacy layer that protects user data.
"""

import re
import hashlib
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from datetime import timedelta
import json

import redis.asyncio as redis

from app.config import settings


@dataclass
class MaskingResult:
    """Result of masking operation."""
    masked_text: str
    mappings: Dict[str, str]  # token -> original value
    masked_fields: List[str]  # list of what was masked


class DataMasker:
    """
    Data masking engine for protecting sensitive information.
    
    Replaces sensitive data with tokens before sending to LLM,
    stores mappings in Redis, and can unmask responses.
    """
    
    # Regex patterns for sensitive data detection
    PATTERNS = {
        # Financial
        "credit_card": r"\b(?:\d{4}[-\s]?){3}\d{4}\b",
        "bank_account": r"\b\d{8,17}\b",  # Common bank account number lengths
        "routing_number": r"\b\d{9}\b",  # US routing numbers
        "ssn": r"\b\d{3}[-\s]?\d{2}[-\s]?\d{4}\b",
        
        # Contact
        "phone": r"\b(?:\+1[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b",
        "email": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b",
        
        # Addresses (simplified - catches most US addresses)
        "street_address": r"\b\d{1,5}\s+[\w\s]{1,30}(?:Street|St|Avenue|Ave|Road|Rd|Boulevard|Blvd|Drive|Dr|Lane|Ln|Way|Court|Ct|Place|Pl)\.?\b",
        "zip_code": r"\b\d{5}(?:-\d{4})?\b",
        
        # IDs
        "passport": r"\b[A-Z]{1,2}\d{6,9}\b",
        "drivers_license": r"\b[A-Z]{1,2}\d{5,8}\b",
        
        # Financial amounts (for context, not always masked)
        "dollar_amount": r"\$[\d,]+(?:\.\d{2})?",
    }
    
    # Fields that should ALWAYS be masked
    ALWAYS_MASK = ["ssn", "credit_card", "bank_account", "routing_number", "passport"]
    
    # Fields that are contextually masked
    CONTEXT_MASK = ["phone", "email", "street_address", "zip_code"]
    
    def __init__(self, redis_client: Optional[redis.Redis] = None):
        self.redis = redis_client
        self._token_counter = 0
    
    async def connect_redis(self):
        """Connect to Redis for storing mappings."""
        if not self.redis:
            self.redis = await redis.from_url(settings.redis_url)
    
    def _generate_token(self, data_type: str) -> str:
        """Generate a unique token for masked data."""
        self._token_counter += 1
        return f"[{data_type.upper()}_{self._token_counter}]"
    
    def _detect_sensitive_data(self, text: str) -> List[Tuple[str, str, int, int]]:
        """
        Detect sensitive data in text.
        
        Returns list of (data_type, matched_text, start_pos, end_pos)
        """
        findings = []
        
        for data_type, pattern in self.PATTERNS.items():
            for match in re.finditer(pattern, text, re.IGNORECASE):
                findings.append((
                    data_type,
                    match.group(),
                    match.start(),
                    match.end()
                ))
        
        # Sort by position (descending) to replace from end to start
        findings.sort(key=lambda x: x[2], reverse=True)
        return findings
    
    async def mask(
        self,
        text: str,
        user_id: str,
        context: str = "general",
        mask_all: bool = False,
    ) -> MaskingResult:
        """
        Mask sensitive data in text.
        
        Args:
            text: The text to mask
            user_id: User ID for storing mappings
            context: Context for masking (affects which fields are masked)
            mask_all: If True, mask all detected sensitive data
        
        Returns:
            MaskingResult with masked text and mappings
        """
        findings = self._detect_sensitive_data(text)
        mappings = {}
        masked_fields = []
        masked_text = text
        
        for data_type, matched_text, start, end in findings:
            # Decide whether to mask based on type and context
            should_mask = (
                data_type in self.ALWAYS_MASK or
                mask_all or
                (data_type in self.CONTEXT_MASK and context in ["llm", "external"])
            )
            
            if should_mask:
                token = self._generate_token(data_type)
                mappings[token] = matched_text
                masked_fields.append(data_type)
                
                # Replace in text (we go backwards so positions stay valid)
                masked_text = masked_text[:start] + token + masked_text[end:]
        
        # Store mappings in Redis with TTL
        if mappings and self.redis:
            mapping_key = f"mask:{user_id}:{hashlib.sha256(text.encode()).hexdigest()[:16]}"
            await self.redis.setex(
                mapping_key,
                timedelta(hours=1),  # Mappings expire after 1 hour
                json.dumps(mappings)
            )
        
        return MaskingResult(
            masked_text=masked_text,
            mappings=mappings,
            masked_fields=list(set(masked_fields))
        )
    
    async def unmask(
        self,
        text: str,
        mappings: Optional[Dict[str, str]] = None,
        user_id: Optional[str] = None,
        original_text_hash: Optional[str] = None,
    ) -> str:
        """
        Unmask tokens in text back to original values.
        
        Args:
            text: Text with tokens to unmask
            mappings: Direct mappings dict (if available)
            user_id: User ID to look up mappings from Redis
            original_text_hash: Hash of original text for Redis lookup
        
        Returns:
            Text with tokens replaced by original values
        """
        if not mappings and self.redis and user_id and original_text_hash:
            mapping_key = f"mask:{user_id}:{original_text_hash}"
            stored = await self.redis.get(mapping_key)
            if stored:
                mappings = json.loads(stored)
        
        if not mappings:
            return text
        
        unmasked = text
        for token, original in mappings.items():
            unmasked = unmasked.replace(token, original)
        
        return unmasked
    
    def mask_dict(
        self,
        data: Dict,
        fields_to_mask: List[str],
    ) -> Tuple[Dict, Dict[str, str]]:
        """
        Mask specific fields in a dictionary.
        
        Useful for masking structured data before logging or external APIs.
        
        Args:
            data: Dictionary with data
            fields_to_mask: List of field names to mask
        
        Returns:
            Tuple of (masked_data, mappings)
        """
        mappings = {}
        masked_data = data.copy()
        
        for field in fields_to_mask:
            if field in masked_data and masked_data[field]:
                token = self._generate_token(field)
                mappings[token] = str(masked_data[field])
                masked_data[field] = token
        
        return masked_data, mappings


# Global masker instance
_masker: Optional[DataMasker] = None


async def get_masker() -> DataMasker:
    """Get or create the global data masker instance."""
    global _masker
    if _masker is None:
        _masker = DataMasker()
        await _masker.connect_redis()
    return _masker


async def mask_for_llm(text: str, user_id: str) -> MaskingResult:
    """
    Convenience function to mask text before sending to LLM.
    
    This should be called on ALL user data before it goes to OpenAI.
    
    Example:
        user_input = "Transfer $5000 to account 1234567890"
        result = await mask_for_llm(user_input, user_id)
        # result.masked_text = "Transfer $5000 to account [BANK_ACCOUNT_1]"
        
        # Send to LLM
        llm_response = await call_openai(result.masked_text)
        
        # Unmask response if needed
        final_response = await unmask_llm_response(llm_response, result.mappings)
    """
    masker = await get_masker()
    return await masker.mask(text, user_id, context="llm", mask_all=False)


async def unmask_llm_response(text: str, mappings: Dict[str, str]) -> str:
    """Unmask an LLM response using the original mappings."""
    masker = await get_masker()
    return await masker.unmask(text, mappings=mappings)
