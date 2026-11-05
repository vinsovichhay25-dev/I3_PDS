# a. Check whether a year is a leap year
def is_leap(year):
    """Check whether a year is a leap year."""
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0

# b. Return the number of days in a month
def days_in_month(month, year):
    """Return the number of days in a given month and year."""
    if month < 1 or month > 12:
        return None

    if month == 2:
        if is_leap(year):
            return 29
        return 28

    if month in (4, 6, 9, 11):
        return 30

    return 31

# c. Print whether each year is a leap year
for year in [1900, 2000, 2024, 2026]:
    result = "leap" if is_leap(year) else "not leap"
    print(f"{year} {result}")

# Test days_in_month()
print(
    f"Feb 2024: {days_in_month(2, 2024)} | "
    f"Feb 2026: {days_in_month(2, 2026)} | "
    f"Apr: {days_in_month(4, 2026)} | "
    f"month 13: {days_in_month(13, 2026)}"
)

# d. Count leap years from 2000 to 2100
count = 0

for year in range(2000, 2101):
    if is_leap(year):
        count += 1

print(f"Leap years from 2000 to 2100: {count}")