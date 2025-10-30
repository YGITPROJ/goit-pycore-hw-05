#
#
#


def input_error(func):
    """Декоратор"""

    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me name and phone please."
        except KeyError:
            return "Contact not found."
        except IndexError:
            return "Enter contact name."

    return inner


@input_error
def add_contact(args, contacts):
    """Додає контакт"""

    name, phone = args

    if name in contacts:
        contacts[name] = phone
        return f"Contact '{name}' updated."
    else:
        contacts[name] = phone
        return f"Contact '{name}' added."


@input_error
def change_contact(args, contacts):
    """Змінює контакт."""

    name, new_phone = args

    if name in contacts:
        contacts[name] = new_phone
        return f"Contact '{name}' phone updated to {new_phone}."
    else:
        return f"Contact '{name}' not found."


@input_error
def show_phone(args, contacts):
    """Показує телефон."""

    name = args[0]

    return contacts[name]


def show_all(contacts):
    """Показує всі контакти."""
    if not contacts:
        return "No contacts found."

    result_lines = []
    for name, phone in contacts.items():
        result_lines.append(f"{name}: {phone}")

    return "\n".join(result_lines)


def parse_input(user_input):
    parts = user_input.split()
    if not parts:
        return None, []
    cmd = parts[0].strip().lower()
    args = parts[1:]
    return cmd, args


def main():
    contacts = {}
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")

        parsed_data = parse_input(user_input)
        if not parsed_data[0]:
            print("Invalid command. Please try again.")
            continue

        command, args = parsed_data

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")

        elif command == "add":
            # декоратор
            response = add_contact(args, contacts)
            print(response)

        elif command == "change":
            # декоратор
            response = change_contact(args, contacts)
            print(response)

        elif command == "phone":
            # декоратор
            response = show_phone(args, contacts)
            print(response)

        elif command == "all":
            # без декоратора
            response = show_all(contacts)
            print(response)

        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
