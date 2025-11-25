import re
from typing import Any

from pydantic import BaseModel, ConfigDict, model_validator

from src.exceptions import UKPostalCodeException

from .inward_code import InwardCode
from .outward_code import OutwardCode


class UKPostalCode(BaseModel):
    """
        Main model representing a full UK postal code.
        Consists of nested InwardCode and OutwardCode models.
        """
    model_config = ConfigDict(frozen=True)

    inward: InwardCode
    outward: OutwardCode

    @classmethod
    def parse(cls, postcode: str) -> "UKPostalCode":
        """
                Parses a string and creates a UKPostalCode instance.

                This is a wrapper method for `model_validate`.

                Args:
                    postcode (str): The postal code as a string (e.g., "SW1A 1AA").

                Returns:
                    UKPostalCode: The validated postal code object.
                """
        return cls.model_validate(postcode)

    @model_validator(mode="before")
    @classmethod
    def parse_input(cls, data: Any) -> dict[str, Any]:
        """
                Pre-processes input data before the actual Pydantic validation.

                Actions:
                1. Checks data type (must be a string).
                2. Removes spaces and converts to uppercase.
                3. Handles the historical exception 'GIR 0AA'.
                4. Checks the length of the normalized code (5-7 characters).
                5. Splits the code into outward and inward parts, using the fact
                   that the Inward Code is always the last 3 characters.
                6. Extracts components (area, district, sector, unit) using regular expressions.

                Args:
                    data (Any): Input data (expected string).

                Returns:
                    dict[str, Any]: A dictionary ready to be passed to Inward/OutwardCode constructors.

                Raises:
                    UKPostalCodeException: In case of invalid type, length, or format.
                """
        if not isinstance(data, str):
            raise UKPostalCodeException.create_invalid_input_type()

        normalized_code = data.replace(" ", "").strip().upper()

        if normalized_code == "GIR0AA":
            return {"outward": {"area": "GIR", "district": "0"}, "inward": {"sector": "0", "unit": "AA"}}

        if len(normalized_code) < 5 or len(normalized_code) > 7:
            raise UKPostalCodeException.create_invalid_input_length()

        inward_part = normalized_code[-3:]
        outward_part = normalized_code[:-3]

        if match := re.match(r"^([A-Z]{1,2})(\d[A-Z\d]?)$", outward_part):
            area, district = match.groups()
        else:
            raise UKPostalCodeException.create_invalid_outward()

        if not re.match(r"^\d[A-Z]{2}$", inward_part):
            raise UKPostalCodeException.create_invalid_outward()

        return {
            "outward": {"area": area, "district": district},
            "inward": {"sector": inward_part[0], "unit": inward_part[1:]},
        }

    def __str__(self) -> str:
        if self.outward.area == "GIR":
            return "GIR 0AA"
        return f"{self.outward.area}{self.outward.district} {self.inward.sector}{self.inward.unit}"

    def __repr__(self) -> str:
        return f"<UKPostalCode(outward='{self.outward}', inward='{self.inward}')>"
