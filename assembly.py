
from __future__ import annotations

from typing import List
from sqlalchemy import (
    ForeignKey,
    String
)
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)
from base import Base

class Assembly(Base):

    __tablename__ = "assemblies"

    assembly_part_number: Mapped[str] = mapped_column(  
        "assemmbly_part_number",  # Note: DB column has typo with 3 m's
        String(10),
        ForeignKey("parts.part_number", name="assemblies_parts"),
        primary_key=True,
    )

    # Relationships
    part: Mapped["Part"] = relationship(          #return to Part Object using Mapped[Part]
        "Part",
        back_populates="assembly",
        uselist=False,          # one-to-one relationship
    )
    usages: Mapped[List["Usage"]] = relationship(         #1-to-many relationship
        "Usage",
        back_populates="assembly",
        cascade="all, delete-orphan",
    )
    parts: Mapped[List["Part"]] = relationship(              #many-to-many relationship
        "Part",
        secondary="usages",
        primaryjoin="Assembly.assembly_part_number == Usage.assemblies_assembly_part_number",
        secondaryjoin="Part.part_number == Usage.parts_part_number",
        viewonly=True,
    )