from pathlib import Path

#Exercise 1
def total_salary(path):
    try:
        with open(path, 'r', encoding= "utf-8") as salary_file:
            list_salary = salary_file.readlines()
            new_list = []
            for item in list_salary:
                name, salary = item.split(',')
                new_list.append(int(salary.strip()))
                sum_salary = sum(new_list)
                avg_salary = sum_salary/len(new_list)
            return f'The sum of salaries: {sum_salary}\nThe average salary: {round(avg_salary)}'
    except FileNotFoundError:
        print('File not found.')

print(total_salary('salaries.txt'))

#Exercise 2

def get_cats_info(path):
    try:
        with open(path, 'r', encoding= "utf-8") as cat_file:
            cat_list = []
            cats_together = cat_file.readlines()
            for cat in cats_together:
                id_num, cat_name, cat_age = cat.split(',')
                cat_list.append({"id": id_num, "name": cat_name, "age": cat_age.strip()})
            return cat_list
    except FileNotFoundError:
        print('File not found.')

print(get_cats_info('cats_info.txt'))

#Exercise 3: I've tried ahahah

import sys
import colorama
root = Path(__file__).parent

my_path = Path(sys.path[0])

def directories_of_path(my_path):
    try:
        for path in my_path.iterdir():
            if path.is_dir():
                print(f'{colorama.Fore.RED} {path.relative_to(root)}')
            elif path.is_file():
                print(f"{colorama.Fore.BLUE} {path.relative_to(root)}")
            else:
                print("File is neither directory nor file")
    except FileNotFoundError:
        print("File not found.")

print(directories_of_path(my_path))

#Exercise 4

def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

def add_contact(args, contacts):
    name, phone = args
    if name not in contacts:
        contacts[name] = phone
        variable = "added"
    else:
        contacts[name] = phone
        variable = "changed"
    return f"Contact {variable}."

def what_number(args, contacts):
    name = args[0]
    try:
        return contacts[name]
    except KeyError:
        return f"Current name was not found in dictionary."

def all_contacts(contacts):
    return contacts


def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    try:
        while True:
            user_input = input("Enter a command: ")
            command, *args = parse_input(user_input)

            if command in ["close", "exit"]:
                print("Good bye!")
                break
            elif command == "hello":
                print("How can I help you?")
            elif command in ["add", "change"]:
                print(add_contact(args, contacts))
            elif command == "phone":
                print(what_number(args, contacts))
            elif command == "all":
                print(all_contacts(contacts))
            else:
                print("Invalid command.")
    except ValueError:
        print("Please input with commands 'add', 'change', 'phone' one or more values")

if __name__ == "__main__":
    main()