from __future__ import annotations

from typing import List
from sqlalchemy import (
    CheckConstraint,
    Identity,
    Integer,
    String,
)
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)
from base import Base

class Vendor(Base):
    __tablename__ = "vendors"

    vendor_id: Mapped[int] = mapped_column(
        Integer,
        Identity(always=True),
        primary_key=True,
    )
    supplier_name: Mapped[str] = mapped_column(String(80), nullable=False)

    __table_args__ = (
        CheckConstraint("length(supplier_name) >= 3", name="vendors_supplier_name_len_ck"),
    )

    # Relationships
    piece_parts: Mapped[List["PiecePart"]] = relationship(
        "PiecePart",
        back_populates="vendor",
        cascade="save-update",
    )