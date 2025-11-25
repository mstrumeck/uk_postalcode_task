class UKPostalCodeException(ValueError):
    @classmethod
    def create_invalid_input_type(cls):
        return cls("Postcode must be a string.")

    @classmethod
    def create_invalid_input_length(cls):
        return cls("Postcode must be between 5 and 7 characters long.")

    @classmethod
    def create_invalid_outward(cls):
        return cls("Invalid inward code format. Expected digit followed by two letters.")


class OutwardCodeException(ValueError):
    @classmethod
    def create_contain_only_letters(cls):
        return cls("Postcode area must contain only letters.")

    @classmethod
    def create_invalid_postcode_format(cls):
        return cls("Invalid postcode area format.")

    @classmethod
    def create_invalid_digit(cls):
        return cls("District must be a single digit (0-9), double digit (10-99), or digit followed by a letter.")

    @classmethod
    def create_invalid_letter(cls, area_length: int, allowed: str, letter: str):
        return cls(f"District letter for {area_length}-letter area must be one of: {allowed}. Found: {letter}")


class InwardCodeException(ValueError):
    @classmethod
    def create_invalid_sector(cls):
        return cls("Postcode sector must be a single digit (0-9).")

    @classmethod
    def create_invalid_unit_length(cls):
        return cls("Postcode unit must consist of exactly 2 letters.")

    @classmethod
    def create_invalid_letter(cls, forbidden_chars: set[str], found_forbidden: list[str]):
        return cls(
            f"Postcode unit cannot contain letters:"
            f" {', '.join(sorted(forbidden_chars))}. Found: {', '.join(found_forbidden)}."
        )
