def is_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

def get_days_in_month(month, year):
    if month == "January" or month == "january":
        days = 31
    elif month == "February" or month == "february":
        if is_leap_year(year):
            days = 29
        else:
            days = 28
    elif month == "March" or month == "march":
        days = 31
    elif month == "April" or month == "april":
        days = 30
    elif month == "May" or month == "may":
        days = 31
    elif month == "June" or month == "june":
        days = 30
    elif month == "July" or month == "july":
        days = 31
    elif month == "August" or month == "august":
        days = 31
    elif month == "September" or month == "september":
        days = 30
    elif month == "October" or month == "october":
        days = 31
    elif month == "November" or month == "november":
        days = 30
    elif month == "December" or month == "december":
        days = 31
    else:
        return f"Error: '{month}' is not a valid month name."

    return f"{month} {year} has {days} days."
month_input = input("Enter the name of a month: ")
year_input = int(input("Enter a year: "))
print(get_days_in_month(month_input, year_input))

