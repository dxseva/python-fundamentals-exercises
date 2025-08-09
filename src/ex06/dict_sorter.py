list_of_tuples = [
    ('Russia', '25'),
    ('France', '132'),
    ('Germany', '132'),
    ('Spain', '178'),
    ('Italy', '162'),
    ('Portugal', '17'),
    ('Finland', '3'),
    ('Hungary', '2'),
    ('The Netherlands', '28'),
    ('The USA', '610'),
    ('The United Kingdom', '95'),
    ('China', '83'),
    ('Iran', '76'),
    ('Turkey', '65'),
    ('Belgium', '34'),
    ('Canada', '28'),
    ('Switzerland', '26'),
    ('Brazil', '25'),
    ('Austria', '14'),
    ('Israel', '12')
]

# Convert to dictionary
new_dict = {}
for country, code in list_of_tuples:
    new_dict[country] = code

# Define the sorting key
def sort_key(item):
    country, code = item
    return (-int(code), country.lower())  # negative for descending by number, then alphabetical

sorted_items = sorted(new_dict.items(), key=sort_key)

for country, code in sorted_items:
    print(f"'{code}' : '{country}'")
