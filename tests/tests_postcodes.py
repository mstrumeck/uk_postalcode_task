import pytest
from pydantic import ValidationError

from src import UKPostalCode


@pytest.mark.parametrize(
    "input_code,output_code",
    [
        ("M1 1AE", "M1 1AE"),
        ("B1 1AA", "B1 1AA"),
        ("E1 6AN", "E1 6AN"),
        ("G1 1AA", "G1 1AA"),
        ("L1 8JQ", "L1 8JQ"),
        ("N1 9GU", "N1 9GU"),
        ("S1 1AA", "S1 1AA"),
        ("W1 1AA", "W1 1AA"),
        ("M60 1NW", "M60 1NW"),
        ("B99 1AA", "B99 1AA"),
        ("N10 1AA", "N10 1AA"),
        ("W1A 0AX", "W1A 0AX"),
        ("W1P 1HQ", "W1P 1HQ"),
        ("E1W 1AA", "E1W 1AA"),
        ("N1C 4AG", "N1C 4AG"),
        ("CR2 6XH", "CR2 6XH"),
        ("DN1 1AA", "DN1 1AA"),
        ("SW1 1AA", "SW1 1AA"),
        ("PO1 3AX", "PO1 3AX"),
        ("DN55 1PT", "DN55 1PT"),
        ("SE10 0DX", "SE10 0DX"),
        ("SW19 4EU", "SW19 4EU"),
        ("EC1A 1BB", "EC1A 1BB"),
        ("EC1N 2PL", "EC1N 2PL"),
        ("WC1A 1AA", "WC1A 1AA"),
        ("SW1A 1AA", "SW1A 1AA"),
        ("SW1A 2AA", "SW1A 2AA"),
        ("GIR 0AA", "GIR 0AA"),
        ("GIR0AA", "GIR 0AA"),
        ("gir 0aa", "GIR 0AA"),
        ("IM1 1AA", "IM1 1AA"),
        ("IM9 4EB", "IM9 4EB"),
        ("GY1 1AA", "GY1 1AA"),
        ("JE2 3AA", "JE2 3AA"),
        ("SW1A1AA", "SW1A 1AA"),
        ("EC1A1BB", "EC1A 1BB"),
        ("M11AE", "M1 1AE"),
        ("sw1a 1aa", "SW1A 1AA"),
        ("ec1a 1bb", "EC1A 1BB"),
        ("m1 1ae", "M1 1AE"),
        ("  SW1A 1AA  ", "SW1A 1AA"),
    ],
)
def test_valid_postcodes(input_code: str, output_code: str):
    result = UKPostalCode.model_validate(input_code)
    assert str(result) == output_code


@pytest.mark.parametrize(
    "postcode,message",
    [
        ("M1 1A", "Value error, Postcode must be between 5 and 7 characters long."),
        ("M11A", "Value error, Postcode must be between 5 and 7 characters long."),
        ("SW1AA 1AAA", "Value error, Postcode must be between 5 and 7 characters long."),
        ("SW1AA1AAA", "Value error, Postcode must be between 5 and 7 characters long."),
        ("I1 1AA", "Value error, Invalid postcode area format."),
        ("IA1 1AA", "Value error, Invalid postcode area format."),
        ("Q1 1AA", "Value error, Invalid postcode area format."),
        ("QA1 1AA", "Value error, Invalid postcode area format."),
        ("V1 1AA", "Value error, Invalid postcode area format."),
        ("VA1 1AA", "Value error, Invalid postcode area format."),
        ("X1 1AA", "Value error, Invalid postcode area format."),
        ("XA1 1AA", "Value error, Invalid postcode area format."),
        ("AI1 1AA", "Value error, Invalid postcode area format."),
        ("AJ1 1AA", "Value error, Invalid postcode area format."),
        ("SW1A 1AC", "Value error, Postcode unit cannot contain letters: C, I, K, M, O, V. Found: C."),
        ("SW1A 1AI", "Value error, Postcode unit cannot contain letters: C, I, K, M, O, V. Found: I."),
        ("SW1A 1AK", "Value error, Postcode unit cannot contain letters: C, I, K, M, O, V. Found: K."),
        ("SW1A 1AM", "Value error, Postcode unit cannot contain letters: C, I, K, M, O, V. Found: M."),
        ("SW1A 1AO", "Value error, Postcode unit cannot contain letters: C, I, K, M, O, V. Found: O."),
        ("SW1A 1AV", "Value error, Postcode unit cannot contain letters: C, I, K, M, O, V. Found: V."),
        ("SW1A 1CA", "Value error, Postcode unit cannot contain letters: C, I, K, M, O, V. Found: C."),
        ("SW1A 1IA", "Value error, Postcode unit cannot contain letters: C, I, K, M, O, V. Found: I."),
        ("SW1A 1KA", "Value error, Postcode unit cannot contain letters: C, I, K, M, O, V. Found: K."),
        ("SW1A 1MA", "Value error, Postcode unit cannot contain letters: C, I, K, M, O, V. Found: M."),
        ("SW1A 1OA", "Value error, Postcode unit cannot contain letters: C, I, K, M, O, V. Found: O."),
        ("SW1A 1VA", "Value error, Postcode unit cannot contain letters: C, I, K, M, O, V. Found: V."),
        (
            "M01 1AA",
            "Value error, District must be a single digit (0-9), double digit (10-99), or digit followed by a letter.",
        ),
        (
            "SW01 1AA",
            "Value error, District must be a single digit (0-9), double digit (10-99), or digit followed by a letter.",
        ),
        ("W1I 1AA", "Value error, District letter for 1-letter area must be one of: ABCDEFGHJKPSTUW. Found: I"),
        ("W1L 1AA", "Value error, District letter for 1-letter area must be one of: ABCDEFGHJKPSTUW. Found: L"),
        ("W1M 1AA", "Value error, District letter for 1-letter area must be one of: ABCDEFGHJKPSTUW. Found: M"),
        ("W1N 1AA", "Value error, District letter for 1-letter area must be one of: ABCDEFGHJKPSTUW. Found: N"),
        ("W1O 1AA", "Value error, District letter for 1-letter area must be one of: ABCDEFGHJKPSTUW. Found: O"),
        ("W1Q 1AA", "Value error, District letter for 1-letter area must be one of: ABCDEFGHJKPSTUW. Found: Q"),
        ("W1R 1AA", "Value error, District letter for 1-letter area must be one of: ABCDEFGHJKPSTUW. Found: R"),
        ("W1V 1AA", "Value error, District letter for 1-letter area must be one of: ABCDEFGHJKPSTUW. Found: V"),
        ("W1X 1AA", "Value error, District letter for 1-letter area must be one of: ABCDEFGHJKPSTUW. Found: X"),
        ("W1Y 1AA", "Value error, District letter for 1-letter area must be one of: ABCDEFGHJKPSTUW. Found: Y"),
        ("W1Z 1AA", "Value error, District letter for 1-letter area must be one of: ABCDEFGHJKPSTUW. Found: Z"),
        ("EC1C 1AA", "Value error, District letter for 2-letter area must be one of: ABEHMNPRVWXY. Found: C"),
        ("EC1D 1AA", "Value error, District letter for 2-letter area must be one of: ABEHMNPRVWXY. Found: D"),
        ("EC1F 1AA", "Value error, District letter for 2-letter area must be one of: ABEHMNPRVWXY. Found: F"),
        ("EC1G 1AA", "Value error, District letter for 2-letter area must be one of: ABEHMNPRVWXY. Found: G"),
        ("EC1I 1AA", "Value error, District letter for 2-letter area must be one of: ABEHMNPRVWXY. Found: I"),
        ("EC1J 1AA", "Value error, District letter for 2-letter area must be one of: ABEHMNPRVWXY. Found: J"),
        ("EC1K 1AA", "Value error, District letter for 2-letter area must be one of: ABEHMNPRVWXY. Found: K"),
        ("EC1L 1AA", "Value error, District letter for 2-letter area must be one of: ABEHMNPRVWXY. Found: L"),
        ("EC1O 1AA", "Value error, District letter for 2-letter area must be one of: ABEHMNPRVWXY. Found: O"),
        ("EC1Q 1AA", "Value error, District letter for 2-letter area must be one of: ABEHMNPRVWXY. Found: Q"),
        ("EC1S 1AA", "Value error, District letter for 2-letter area must be one of: ABEHMNPRVWXY. Found: S"),
        ("EC1T 1AA", "Value error, District letter for 2-letter area must be one of: ABEHMNPRVWXY. Found: T"),
        ("EC1U 1AA", "Value error, District letter for 2-letter area must be one of: ABEHMNPRVWXY. Found: U"),
        ("EC1Z 1AA", "Value error, District letter for 2-letter area must be one of: ABEHMNPRVWXY. Found: Z"),
        (123, "Value error, Postcode must be a string."),
        (None, "Value error, Postcode must be a string."),
        ("1AA 1AA", "Value error, Invalid inward code format. Expected digit followed by two letters."),
        ("AAA1 1AA", "Value error, Invalid inward code format. Expected digit followed by two letters."),
        ("A1 1A", "Value error, Postcode must be between 5 and 7 characters long."),
        ("A1 1AAA", "Value error, Invalid inward code format. Expected digit followed by two letters."),
        ("A1 AAA", "Value error, Invalid inward code format. Expected digit followed by two letters."),
    ],
)
def test_invalid_postcodes(postcode: str, message: str):
    with pytest.raises(ValidationError) as exc_info:
        UKPostalCode.model_validate(postcode)

    error_json = exc_info.value.errors()
    assert len(error_json) == 1

    error = error_json[0]

    assert error["type"] == "value_error"
    assert error["msg"] == message
