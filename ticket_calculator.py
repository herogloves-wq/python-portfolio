"""Calculate the total cost of a ticket order."""

from decimal import Decimal, InvalidOperation, localcontext


def read_price():
    while True:
        try:
            price = Decimal(input("Price per ticket? "))
            if price.is_finite() and price >= 0:
                rounded_price = price.quantize(Decimal("0.01"))
                if price == rounded_price:
                    return rounded_price.copy_abs()
        except InvalidOperation:
            pass

        print("Enter a non-negative price with up to two decimal places.")


def read_quantity():
    while True:
        try:
            quantity = int(input("How many tickets? "))
            if quantity > 0:
                return quantity
        except ValueError:
            pass

        print("Enter a whole number greater than zero.")


def main():
    try:
        price = read_price()
        tickets = read_quantity()
    except (EOFError, KeyboardInterrupt):
        print("\nCalculation canceled.")
        return

    with localcontext() as context:
        # Allow enough digits for the multiplication to stay exact.
        context.prec = len(price.as_tuple().digits) + len(str(tickets))
        total = price * tickets

    print(f"Total cost: {total:,.2f}")


if __name__ == "__main__":
    main()
