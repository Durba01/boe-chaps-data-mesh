"""
Bank of England - Data Governance Layer
Standard: ISO 20022 pacs.008 (High-Value Payments)
Purpose: Strict schema validation and PII (Personal Identifiable Information) identification.
"""

from pydantic import BaseModel, Field, field_validator, ConfigDict
from datetime import datetime
from typing import Optional
import uuid

class CHAPSPaymentContract(BaseModel):
    """ 
    This represents the "Gold Standard" for a CHAPS payment at the Bank.
    Aligned with ISO 20022 elements.
    """
    # Security & Lineage
    message_id: str = Field(..., description="Unique ISO 20022 Message Identification")
    uetr: uuid.UUID = Field(..., description="Unique End-to-End Transaction Reference (SWIFT Standard)")
    
    # Financial Metadata
    settlement_date: datetime
    instructed_amount: float = Field(..., gt=0, description="Payment amount must be positive")
    currency: str = Field(default="GBP", pattern="^[A-Z]{3}$")
    
    # Counterparty Details (FIBO Aligned)
    debtor_name: str = Field(..., min_length=2)
    debtor_account: str = Field(..., description="IBAN or Account Number")
    creditor_name: str = Field(..., min_length=2)
    creditor_account: str = Field(..., description="IBAN or Account Number")
    
    # Governance Metadata (Simulating Microsoft Purview Tags)
    classification: str = Field(default="RESTRICTED")
    retention_period_yrs: int = Field(default=7)

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "message_id": "BOE-CHAPS-2026-X110",
                "uetr": "550e8400-e29b-41d4-a716-446655440000",
                "settlement_date": "2026-08-01T10:00:00",
                "instructed_amount": 12500000.50,
                "currency": "GBP",
                "debtor_name": "Barclays Bank PLC",
                "debtor_account": "GB29BARC20202012345678",
                "creditor_name": "HSBC UK Bank",
                "creditor_account": "GB33MIDL40404087654321"
            }
        }
    )

    @field_validator('currency')
    @classmethod
    def validate_currency(cls, v: str) -> str:
        # Lead Architect Decision: Support major settlement currencies for interoperability
        allowed = ['GBP', 'USD', 'EUR']
        if v not in allowed:
            raise ValueError(f"Currency {v} is not authorized for this settlement rail.")
        return v