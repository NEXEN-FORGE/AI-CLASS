import re
import math


def calculate_average(numbers):
    if not numbers:
        raise ValueError("The list cannot be empty.")

    return sum(numbers) / len(numbers)


def main():
    print("=" * 45)
    print("          MIANGIN CALCULATOR")
    print("=" * 45)

    try:
        user_input = input(
            "Adad khod ra ba(space) ya ba (,) vared konid: "
        )

        values = re.split(r"[,\s]+", user_input.strip())

        values = [value for value in values if value]

        if not values:
            print("Error: Lotfan kamelan adad vared konid.")
            return


        numbers = [float(value) for value in values]

        if not all(math.isfinite(number) for number in numbers):
            print("Error: Adad bayad sahih va mahdod bashad.")
            return

        average = calculate_average(numbers)
        total = sum(numbers)

        print("\n" + "=" * 45)
        print("              RESULTS")
        print("=" * 45)

        print(f"Numbers:     {numbers}")
        print(f"tedad_adad:  {len(numbers)}")
        print(f"majmoe_adad: {total:.2f}")
        print(f"Miangin:     {average:.2f}")

        print("=" * 45)

    except ValueError:
        print(
            "Error: Lotfan faghat adad vared konid. "
            "Comma ya fasele lazem ast."
        )


if __name__ == "__main__":
    main()