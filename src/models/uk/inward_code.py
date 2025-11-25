import re

from pydantic import BaseModel, field_validator

from src.exceptions import InwardCodeException


class InwardCode(BaseModel):
    """
    Represents the inward part of a UK postal code (Inward Code).
    Consists of a digit (sector) and two letters (unit).
    """

    sector: str
    unit: str

    @field_validator("sector")
    @classmethod
    def validate_sector(cls, value: str) -> str:
        """
        Validates the postal code sector.

        Rules:
        - Must be a single digit (0-9).

        Args:
            value (str): The sector value.

        Returns:
            str: The validated value.

        Raises:
            InwardCodeException: If the format is invalid.
        """
        value = value.strip()
        if not re.match(r"^\d$", value):
            raise InwardCodeException.create_invalid_sector()
        return value

    @field_validator("unit")
    @classmethod
    def validate_unit(cls, value: str) -> str:
        """
        Validates the postal code unit.

        Rules:
        - Must consist of exactly two letters.
        - Cannot contain letters: C, I, K, M, O, V (to avoid confusion with digits or visual similarity).

        Args:
            value (str): The unit value.

        Returns:
            str: The validated value (uppercase).

        Raises:
            InwardCodeException: If the length is incorrect or contains forbidden characters.
        """
        value = value.strip().upper()

        if not re.match(r"^[A-Z]{2}$", value):
            raise InwardCodeException.create_invalid_unit_length()

        forbidden_chars = set("CIKMOV")
        found_forbidden = [char for char in value if char in forbidden_chars]

        if found_forbidden:
            raise InwardCodeException.create_invalid_letter(forbidden_chars, found_forbidden)

        return value

    def __str__(self):
        return f"{self.sector}{self.unit}"

    def __repr__(self):
        return f"<InwardCode(sector='{self.sector}', unit='{self.unit}')>"
