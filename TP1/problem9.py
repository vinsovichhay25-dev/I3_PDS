# a. Calculate the electricity bill
def electricity_bill(kwh):
    """Calculate the electricity bill including service fee and VAT."""
    if kwh < 0:
        return None

    # Calculate consumption in each tier.
    tier1 = min(kwh, 50)
    tier2 = min(max(kwh - 50, 0), 150)
    tier3 = max(kwh - 200, 0)

    # Calculate the electricity cost.
    cost = tier1 * 480 + tier2 * 610 + tier3 * 730

    # Add service fee and 10% VAT.
    cost = (cost + 2000) * 1.10

    return round(cost)


# b. Print the electricity bill table.
RIEL_PER_USD = 4100

for kwh in [0, 35, 50, 120, 200, 350]:
    bill = electricity_bill(kwh)
    usd = bill / RIEL_PER_USD

    print(
        f"{kwh:3} kWh -> {bill:>8} riel "
        f"(≈ {usd:.2f} USD)"
    )

# c. Ask the user for monthly electricity consumption.
kwh = float(input("\nEnter your monthly consumption (kWh): "))

bill = electricity_bill(kwh)

if bill is None:
    print("Invalid consumption. Please enter a non-negative number.")
else:
    usd = bill / RIEL_PER_USD

    print(f"Your electricity bill: {bill:>8} riel")
    print(f"Equivalent to: {usd:.2f} USD")