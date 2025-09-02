
# Import yahoo finance
import yfinance as yf
# Bring in colorama for fancy printing
from colorama import Fore
# Specify stock ticker
dat = yf.Ticker("IBM")
# Get historical prices
historical_prices = dat.history(period='1mo')
#Filter on closes only
last_month_closes = historical_prices['Close']
print(Fore.YELLOW + str(last_month_closes))
