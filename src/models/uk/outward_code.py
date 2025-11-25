import re

from pydantic import BaseModel, field_validator, model_validator

from src.exceptions import OutwardCodeException


class OutwardCode(BaseModel):
    """
    Represents the outward part of a UK postal code (Outward Code).
    Consists of an area and a district.
    """

    area: str
    district: str

    @field_validator("area")
    @classmethod
    def area_validator(cls, value: str) -> str:
        """
        Validates the postal code area.

        Rules:
        - Must consist only of letters.
        - Supports specific codes like 'GIR' (Girobank) or 'IM' (Isle of Man).
        - Checks letter validity according to the regex for standard UK codes
          (e.g., the first letter cannot be Q, V, X; the second cannot be I, J, Z).

        Args:
            value (str): The area designation.

        Returns:
            str: The validated area (uppercase).

        Raises:
            OutwardCodeException: If the format is invalid.
        """
        value = value.strip().upper()

        if not value.isalpha():
            raise OutwardCodeException.create_contain_only_letters()

        if any([value in ("GIR", "IM"), re.fullmatch(r"[BEGLMNSW]|[A-HJ-PR-UWY][A-HK-Y]", value)]):
            return value

        raise OutwardCodeException.create_invalid_postcode_format()

    @field_validator("district")
    @classmethod
    def district_validator(cls, value: str) -> str:
        """
        Validates the postal code district.

        Rules:
        - Can be a single digit (e.g., '1'), two digits (e.g., '10'), or a digit followed by a letter (e.g., '1A').

        Args:
            value (str): The district designation.

        Returns:
            str: The validated district.

        Raises:
            OutwardCodeException: If the digit/letter format is invalid.
        """
        value = value.strip().upper()

        if any(re.fullmatch(pattern, value) for pattern in (r"\d", r"[1-9]\d", r"\d[A-Z]")):
            return value

        raise OutwardCodeException.create_invalid_digit()

    @model_validator(mode="after")
    def validate_district_letter(self):
        """
        Validates the relationship between the area length and the district letter.

        Rules:
        - Skips validation for codes like 'GIR' or 'IM'.
        - If the district contains a letter (e.g., '1A'), checks if that letter is allowed
          in the context of the area code length (1-letter vs 2-letter area).
          Different sets of letters are allowed for areas of different lengths (e.g., A9A vs AA9A).

        Returns:
            self: The model instance after successful validation.

        Raises:
            OutwardCodeException: If a forbidden letter is used in the district.
        """
        if self.area in ("GIR", "IM"):
            return self

        district = self.district
        area_length = len(self.area)

        if len(district) == 2 and district[1].isalpha():
            letter = district[1]

            allowed = "ABCDEFGHJKPSTUW" if area_length == 1 else "ABEHMNPRVWXY"

            if letter not in allowed:
                raise OutwardCodeException.create_invalid_letter(area_length, allowed, letter)

        return self

    def __str__(self):
        return f"{self.area}{self.district}"

    def __repr__(self):
        return f"<OutwardCode(area='{self.area}', district='{self.district}')>"
