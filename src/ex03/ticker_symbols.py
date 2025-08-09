import sys

def main():
    if len(sys.argv) != 2:
        sys.exit()

    COMPANIES = {
        'Apple': 'AAPL',
        'Microsoft': 'MSFT',
        'Netflix': 'NFLX',
        'Tesla': 'TSLA',
        'Nokia': 'NOK'
    }

    STOCKS = {
        'AAPL': 287.73,
        'MSFT': 173.79,
        'NFLX': 416.90,
        'TSLA': 724.88,
        'NOK': 3.37
    }

    ticker = sys.argv[1].upper()
    company_name = None

    for name, symbol in COMPANIES.items():
        if symbol == ticker:
            company_name = name
            break

    if company_name and ticker in STOCKS:
        print(f"{company_name} {STOCKS[ticker]}")
    else:
        print("Unknown ticker")

if __name__ == '__main__':
    main()
