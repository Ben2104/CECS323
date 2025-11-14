from __future__ import annotations

from typing import List, Optional
from sqlalchemy import String, CheckConstraint
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)
from base import Base

class Part(Base):
    __tablename__ = "parts"

    part_number: Mapped[str] = mapped_column(String(10), primary_key=True)
    part_name: Mapped[str] = mapped_column(String(80), nullable=False)

    __table_args__ = (
        CheckConstraint("length(part_number) >= 1", name="parts_part_number_len_ck"),
        CheckConstraint("length(part_name) >= 3", name="parts_part_name_len_ck"),
    )

    # Relationships
    assembly: Mapped[Optional["Assembly"]] = relationship(
        "Assembly",
        back_populates="part",
        uselist=False,
        cascade="save-update",
    )
    piece_part: Mapped[Optional["PiecePart"]] = relationship(
        "PiecePart",
        back_populates="part",
        uselist=False,
        cascade="save-update",
    )
    usages: Mapped[List["Usage"]] = relationship(
        "Usage",
        back_populates="part",
        cascade="all, delete-orphan",
    )

    # Convenience: assemblies using this part via usages
    assemblies: Mapped[List["Assembly"]] = relationship(
        "Assembly",
        secondary="usages",
        primaryjoin="Part.part_number == Usage.parts_part_number",
        secondaryjoin="Assembly.assembly_part_number == Usage.assemblies_assembly_part_number",
        viewonly=True,
    )
