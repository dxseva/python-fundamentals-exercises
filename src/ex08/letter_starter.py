import sys

emails = [
    'lisa.morgan@corp.com\n',
    'jonah.lee@corp.com\n',
    'sophia.hughes@corp.com\n',
    'michael.taylor@corp.com\n',
    'olivia.bennett@corp.com\n',
    'daniel.clark@corp.com\n',
    'chloe.morris@corp.com\n',
    'ethan.cooper@corp.com\n',
    'mia.reed@corp.com\n',
    'james.bell@corp.com\n'
]


def main():
    if len(sys.argv) != 2:
        raise Exception("Please make sure you wrote email as an argument")

    email_argument = sys.argv[1]
    if "@corp.com" not in email_argument:
        print("Invalid domain")

    for email in emails:
        if email.strip() == email_argument:
            clean_email = email_argument.strip()
            domain_part = clean_email.split("@")
            names_part = domain_part[0].split(".")
            name = names_part[0].capitalize()

            print(f"Dear {name}, welcome to our team.\nWe are sure that it will be a pleasure to work with you.\nThat’s a precondition for the professionals that our company hires.\n")





if __name__ == "__main__":
    main()
