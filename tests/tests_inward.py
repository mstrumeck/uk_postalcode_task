import pytest
from pydantic import ValidationError

from src import InwardCode


@pytest.mark.parametrize(
    "sector,unit",
    [
        ("0", "AA"),
        ("1", "AB"),
        ("9", "ZZ"),
        ("5", "HJ"),
    ],
)
def test_valid_inward_codes(sector: str, unit: str):
    result = InwardCode(sector=sector, unit=unit)
    assert result.sector == sector
    assert result.unit == unit


@pytest.mark.parametrize(
    "sector,unit,message",
    [
        ("0", "AC", "Value error, Postcode unit cannot contain letters: C, I, K, M, O, V. Found: C."),
        ("0", "AI", "Value error, Postcode unit cannot contain letters: C, I, K, M, O, V. Found: I."),
        ("0", "AK", "Value error, Postcode unit cannot contain letters: C, I, K, M, O, V. Found: K."),
        ("0", "AM", "Value error, Postcode unit cannot contain letters: C, I, K, M, O, V. Found: M."),
        ("0", "AO", "Value error, Postcode unit cannot contain letters: C, I, K, M, O, V. Found: O."),
        ("0", "AV", "Value error, Postcode unit cannot contain letters: C, I, K, M, O, V. Found: V."),
        ("A", "AA", "Value error, Postcode sector must be a single digit (0-9)."),
        ("0", "A", "Value error, Postcode unit must consist of exactly 2 letters."),
        ("0", "AAA", "Value error, Postcode unit must consist of exactly 2 letters."),
    ],
)
def test_invalid_inward_codes(sector: str, unit: str, message: str):
    with pytest.raises(ValidationError) as exc_info:
        InwardCode(sector=sector, unit=unit)

    error_json = exc_info.value.errors()
    assert len(error_json) == 1

    error = error_json[0]

    assert error["type"] == "value_error"
    assert error["msg"] == message
