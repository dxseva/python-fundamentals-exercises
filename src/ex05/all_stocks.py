import sys

def main():
    if len(sys.argv) != 2:
        return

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

    input_string = sys.argv[1]
    expressions = input_string.split(',')

    for expr in expressions:
        term = expr.strip()

            continue

        term_upper = term.upper()
        term_cap = term.capitalize()

        for company, ticker in COMPANIES.items():
            if term_upper == ticker:
                print(f"{ticker} is a ticker symbol for {company}")
                break
        else:
            if term_cap in COMPANIES:
                ticker = COMPANIES[term_cap]
                price = STOCKS.get(ticker)
                if price:
                    print(f"{term_cap} stock price is {price}")
            else:
                print(f"{term.strip()} is an unknown company or an unknown ticker symbol")

if __name__ == '__main__':
    main()
