import sys

import click
from pydantic import ValidationError

from src.models.uk import UKPostalCode


@click.command()
@click.argument("postcode")
def main(postcode: str):
    """
        CLI tool for validating UK postal codes.

        Accepts a postal code as an argument, validates it,
        and returns it in a formatted form (with a space) or a list of errors.

        Args:
            postcode (str): The postal code to check.
        """
    try:
        validated_code = UKPostalCode.parse(postcode)
        click.secho(f"{validated_code}", fg="blue")
    except ValidationError as e:
        click.secho(f"Error '{postcode}' is invalid.", fg="red")

        for error in e.errors():
            click.secho(f"  - {error['msg']}", fg="red")

        sys.exit(1)

    except Exception as e:
        click.secho(f"{e}", fg="red")
        sys.exit(1)


if __name__ == "__main__":
    main()
