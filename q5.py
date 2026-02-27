def days_since_birthday(birthday):
    # birthday format: "DD-MM-YYYY"

    parts = birthday.split("-")
    birth_year = int(parts[2])

    current_year = 2026  # set current year manually

    full_years = current_year - birth_year - 1

    days = 0

    year = birth_year + 1

    while year < current_year:
        # check leap year
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            days += 366
        else:
            days += 365

        year += 1

    return days
print(days_since_birthday("28-12-2005"))


