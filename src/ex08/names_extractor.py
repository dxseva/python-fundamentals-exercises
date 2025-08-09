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
    if len(sys.argv) > 1:
        raise Exception("Please make sure you wrote correct number of arguments")

    with open("employees.tsv", "w") as file:
        file.write("Name\tSurname\tE-mail\n")

        for email in emails:
            clean_email = email.strip()
            domain_part = clean_email.split("@")
            names_part = domain_part[0].split(".")
            name = names_part[0].capitalize()
            surname = names_part[1].capitalize()

            file.write(f"{name}\t{surname}\t{clean_email}\n")




if __name__ == "__main__":
    main()
