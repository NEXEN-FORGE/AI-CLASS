from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


CENT = Decimal("0.01")


def parse_number(value):

    translation = str.maketrans(
        "۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩",
        "01234567890123456789"
    )

    value = value.strip().translate(translation)


    if not value:
        raise ValueError("Input cannot be empty!")


    if "," in value and "." in value:
        raise ValueError("Use either dot or comma!")

    value = value.replace(",", ".")

    try:
        number = Decimal(value)

    except InvalidOperation:
        raise ValueError("Please enter a valid number!")

    if not number.is_finite():
        raise ValueError("Invalid number! NaN and Infinity are not allowed.")

    return number


def get_number(prompt, field_name, allow_percent=False):

    value = input(prompt).strip()


    if allow_percent and value.endswith("%"):
        value = value[:-1].strip()

    try:
        return parse_number(value)

    except ValueError as error:
        raise ValueError(f"{field_name}: {error}")


def calculate_discount(price, discount_percent):

    if not price.is_finite() or not discount_percent.is_finite():
        raise ValueError("Numbers must be finite.")

    if price < 0:
        raise ValueError("Price cannot be negative!")

    if not Decimal("0") <= discount_percent <= Decimal("100"):
        raise ValueError("Discount must be between 0 and 100!")

    price = price.quantize(
        CENT,
        rounding=ROUND_HALF_UP
    )

    discount_amount = (
        price * discount_percent / Decimal("100")
    ).quantize(CENT, rounding=ROUND_HALF_UP)

    final_price = price - discount_amount

    return discount_amount, final_price


def main():

    print("=" * 45)
    print("           DISCOUNT CALCULATOR")
    print("=" * 45)

    try:

        price = get_number(
            "Gheimat asli ra vared konid: ",
            "PRICE"
        )


        discount = get_number(
            "Meghdar takhfif ra vared konid: ",
            "DISCOUNT",
            allow_percent=True
        )

        discount_amount, final_price = calculate_discount(
            price,
            discount
        )

        print("\n" + "=" * 45)
        print("              RESULTS")
        print("=" * 45)

        print(f"Original Price:  {price:.2f}")
        print(f"Discount Rate:   {discount:.2f}%")
        print(f"Discount Amount: {discount_amount:.2f}")

        print("-" * 45)

        print(f"Final Price:     {final_price:.2f}")

        print("=" * 45)
        print("Thank you for using my program!")
        print("=" * 45)

    except KeyboardInterrupt:
        print("\nProgram cancelled by user.")

    except (ValueError, InvalidOperation) as error:
        print(f"\nERROR: {error}")
        print("Program stopped. Please run it again manually.")

    except EOFError:
        print("\nERROR: No input received. Program stopped.")


if __name__ == "__main__":
    main()