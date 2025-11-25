import pytest
from pydantic import ValidationError

from src import OutwardCode


@pytest.mark.parametrize(
    "area,district",
    [
        ("B", "1"),
        ("E", "1"),
        ("G", "1"),
        ("L", "1"),
        ("M", "1"),
        ("N", "1"),
        ("S", "1"),
        ("W", "1"),
        ("SW", "1"),
        ("EC", "1"),
        ("WC", "1"),
        ("SE", "1"),
        ("M", "60"),
        ("SW", "19"),
        ("W", "1A"),
        ("EC", "1A"),
    ],
)
def test_valid_outward_codes(area: str, district: str):
    result = OutwardCode(area=area, district=district)
    assert result.area == area
    assert result.district == district


@pytest.mark.parametrize(
    "area,district,message",
    [
        ("I", "1", "Value error, Invalid postcode area format."),
        ("Q", "1", "Value error, Invalid postcode area format."),
        ("V", "1", "Value error, Invalid postcode area format."),
        ("X", "1", "Value error, Invalid postcode area format."),
        ("AI", "1", "Value error, Invalid postcode area format."),
        ("AJ", "1", "Value error, Invalid postcode area format."),
        (
            "M",
            "00",
            "Value error, District must be a single digit (0-9), double digit (10-99), or digit followed by a letter.",
        ),
        (
            "M",
            "01",
            "Value error, District must be a single digit (0-9), double digit (10-99), or digit followed by a letter.",
        ),
        (
            "SW",
            "09",
            "Value error, District must be a single digit (0-9), double digit (10-99), or digit followed by a letter.",
        ),
        ("W", "1Z", "Value error, District letter for 1-letter area must be one of: ABCDEFGHJKPSTUW. Found: Z"),
        ("EC", "1Z", "Value error, District letter for 2-letter area must be one of: ABEHMNPRVWXY. Found: Z"),
    ],
)
def test_invalid_outward_codes(area: str, district: str, message: str):
    with pytest.raises(ValidationError) as exc_info:
        OutwardCode(area=area, district=district)

    error_json = exc_info.value.errors()
    assert len(error_json) == 1

    error = error_json[0]

    assert error["type"] == "value_error"
    assert error["msg"] == message
