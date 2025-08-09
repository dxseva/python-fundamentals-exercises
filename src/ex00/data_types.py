def data_types():
    a = 1
    b = 'stop'
    c = 2.12
    d = True
    e = ['loop', 'key', 49]
    f = {'name': "Kiara", 'number': +998, 'address': "9 Brown Street"}
    g = (1, 2, 3, "apple", True)
    h = {1, 2, 3, 4, 5}
    variables = [type(a).__name__, type(b).__name__, type(c).__name__, type(d).__name__, type(e).__name__, type(f).__name__, type(g).__name__, type(h).__name__]
    print(f"[{', '.join(variables)}]")

if __name__ == '__main__':
    data_types()
