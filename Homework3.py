from datetime import date, datetime, timedelta
import random
import re

# Returns difference between today and target date. If target date is corrupted - returns None
def get_days_from_today(date_str: str) -> int | None:
    try:
        target_date = datetime.strptime(date_str, "%Y-%m-%d").date()
    except ValueError:
        return None

    today = datetime.today().date()
    dates_difference = target_date - today
    return dates_difference.days

def get_numbers_ticket(min_amount_of_tickets: int, max_amount_of_tickets: int, quantity_of_winning_tickets: int) -> list:

    if not isinstance(min_amount_of_tickets, int) or not isinstance(max_amount_of_tickets, int) or not isinstance(quantity_of_winning_tickets, int):
        print("Invalid input! All input values should be integers")
        return list()

    if min_amount_of_tickets < 1:
        print("Minimum number cannot be less than 1.")
        return list()
    if max_amount_of_tickets > 1000:
        print("Maximum number cannot be greater than 1000.")
        return list()
    if min_amount_of_tickets > max_amount_of_tickets:
        print("Minimum number cannot be greater than or equal to maximum number of tickets.")
        return list()
    if quantity_of_winning_tickets <= 0:
        print("Quantity should be greater than 0.")
        return list()
    if quantity_of_winning_tickets > max_amount_of_tickets - min_amount_of_tickets:
        print("Quantity cannot be greater than the total amount of tickets")
        return list()

    numbers = random.sample(range(1000, 5000), quantity_of_winning_tickets)
    result_set = random.sample(numbers, k = quantity_of_winning_tickets)
    result_set.sort()
    return result_set

def normalize_phone(unformatted_phone_number) -> str:
    pattern_to_remove = "\\D" # Remove everything that's not a number
    unformatted_phone_number = re.sub(pattern_to_remove, "", unformatted_phone_number)

    number_len = len(unformatted_phone_number) # Number should have 12 or 10 numbers to be valid
    if number_len == 12:
        unformatted_phone_number = "+" + unformatted_phone_number
        return unformatted_phone_number
    elif number_len == 10:
        unformatted_phone_number = "+38" + unformatted_phone_number
        return unformatted_phone_number
    else:
        return "Not a valid phone number"


def get_upcoming_birthdays(employees: list) -> list[dict]:
    today = date.today()
    birthdays = []

    for user in employees:
        try:
            user_name = user["name"]
            birthday_str = user["birthday"]
        except:
            print("Invalid data in users list! Aborting")
            return birthdays

        try:
            og_birthday_date = datetime.strptime(birthday_str, "%Y.%m.%d").date()
        except:
            print("Invalid birthday date in users list! Aborting")
            return birthdays

        birthday_date_this_year = date(today.year,og_birthday_date.month, og_birthday_date.day)

        # Check if birthday happens on weekend and add offset for congratulation
        if birthday_date_this_year.isoweekday() == 6:
            birthday_date_this_year += timedelta(days=2)
        elif birthday_date_this_year.isoweekday() == 7:
            birthday_date_this_year += timedelta(days=1)


        date_dif = birthday_date_this_year - today
        # Check only 7 upcoming days including today, ignore b-days in past or further in future
        if 7 >= date_dif.days >= 0:
            birthdays.append( {'name': user_name, 'congratulation_date': birthday_date_this_year.strftime("%Y.%m.%d")} )

    return birthdays

# Start

while True:
    target_task = int( input("\n What would you like to do? "
                        "\n 0: Exit"
                        "\n 1: Get Days from today"
                        "\n 2: Get lottery numbers"
                        "\n 3: Format phone number"
                        "\n 4: Get Upcoming Birthdays \n") )

    if target_task == 0:
        break

    elif target_task == 1: # First task block
        input_string = input("Type date in format YYYY-MM-DD ")
        days_from_today = get_days_from_today(input_string)

        if days_from_today is None:
            print("Invalid input date!")
            continue

        if days_from_today > 0:
            print(f"Target date {days_from_today} days from today!")
        elif days_from_today < 0:
            print(f"Target date was {days_from_today} days ago!")
        else:
            print("Target date is today!")

    elif target_task == 2: # Second task block
        print("Please input lottery params. Rules:\n"
              "Min number should be >= 1 \n"
              "Max number should be <= 1000 \n"
              "Quantity should be in range between min and max \n")
        try:
            min_number = int(input("Input min number: "))
            max_number = int(input("Input max number: "))
            quantity = int(input("Input quantity: "))
        except ValueError as err:
            print("Invalid input!")
            continue

        win_numbers = get_numbers_ticket(min_number, max_number, quantity)
        if len(win_numbers) == 0:
            print("No winning numbers provided!")
        else:
            print(f"Winning numbers: {win_numbers}")

    elif target_task == 3: # Third task block
        phone_number = input("Input phone number: ")
        phone_number = normalize_phone(phone_number)
        print(f"Normalized phone number: {phone_number}")

    elif target_task == 4: # Forth task block
        users = [
            {"name": "John Doe", "birthday": "1985.10.9"},
            {"name": "Jane Smith", "birthday": "1990.10.16"},
            {"name": "Mike Kukharuk", "birthday": "1997.11.20"},
            {"name": "Josh Today", "birthday": datetime.today().strftime('%Y.%m.%d')},
            {"name": "Steve Tomorrow", "birthday": (datetime.today() + timedelta(days=1)).strftime('%Y.%m.%d')},
            {"name": "Jackie In-A-Week", "birthday": (datetime.today() + timedelta(days=7)).strftime('%Y.%m.%d')},
        ]
        upcoming_birthdays = get_upcoming_birthdays(users)

        print("Upcoming Birthdays:")
        for upcoming_birthday in upcoming_birthdays:
            print(f"{upcoming_birthday['name']}: {upcoming_birthday['congratulation_date']}")

    else:
        print("Invalid input, try again!")