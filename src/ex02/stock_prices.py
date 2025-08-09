import sys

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

if len(sys.argv) != 2:
    sys.exit()

company_name = sys.argv[1]

if company_name in COMPANIES:
    ticker = COMPANIES[company_name]
    price = STOCKS[ticker]
    print(price)
else:
    print("Unknown company")
