def describe(*number, decimals=2, label="Data"):
    """Print the count, minimum, maximum, and mean of given numbers."""
    if not number:
        print(f"{label}: no values")
        return

    count = len(number)
    minimum = min(number)
    maximum = max(number)
    mean = sum(number) / count

    print(
        f"{label}: n={count}, min={minimum}, max={maximum}, "
        f"mean={mean:.{decimals}f}"
    )

    return (count, minimum, maximum, mean)


def make_tag(text, **style):
    """Create an HTML span tag with the given styles."""
    attributes = " ".join(
        f'{key}="{value}"' for key, value in style.items()
    )
    return f"<span {attributes}>{text}</span>"

square = lambda x: x ** 2
is_adult = lambda age: age >= 18

describe(12, 7, 30, 4)
describe(3.14159, 2.71828, decimals=2, label="Constants")
describe()
print(make_tag("Hello", color="red", size=14))
print(square(9), is_adult(17), is_adult(21))