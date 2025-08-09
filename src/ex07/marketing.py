import sys

clients = ['andrew@gmail.com', 'jessica@gmail.com', 'ted@mosby.com',
           'john@snow.is', 'bill_gates@live.com', 'mark@facebook.com',
           'elon@paypal.com', 'jessica@gmail.com']

participants = ['walter@heisenberg.com', 'vasily@mail.ru',
                'pinkman@yo.org', 'jessica@gmail.com', 'elon@paypal.com',
                'pinkman@yo.org', 'mr@robot.gov', 'eleven@yahoo.com']

recipients = ['andrew@gmail.com', 'jessica@gmail.com', 'john@snow.is']

def get_call_center_list(clients, recipients):
    """Clients who have not seen the promo email yet"""
    return list(set(clients) - set(recipients))

def get_potential_clients(participants, clients):
    """Participants who are not clients"""
    return list(set(participants) - set(clients))

def get_loyalty_program_list(clients, participants):
    """Clients who did not participate in the event"""
    return list(set(clients) - set(participants))

def main():
    if len(sys.argv) != 2:
        raise Exception("Please provide exactly one task name: call_center, potential_clients, or loyalty_program")

    task = sys.argv[1]

    if task == "call_center":
        result = get_call_center_list(clients, recipients)
    elif task == "potential_clients":
        result = get_potential_clients(participants, clients)
    elif task == "loyalty_program":
        result = get_loyalty_program_list(clients, participants)
    else:
        raise Exception("Invalid task name. Use: call_center, potential_clients, or loyalty_program")

    for email in sorted(result):
        print(email)

if __name__ == "__main__":
    main()
