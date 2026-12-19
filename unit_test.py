from mstarpy import Stock, Funds
from mstarpy.search import MorningstarSession
import datetime

session = MorningstarSession()

end_date = datetime.datetime.today()
start_date = end_date - datetime.timedelta(days=30)

print(session.screener_universe("FR", filters={"investmentType" : 'FO'}))

# stock = Stock(
#         "US0378331005",
#         language="en-gb",
#         filters={"exchange": "XNYS"},
#         session=session,
#     )
# print(stock.balanceSheet())

# fund = Funds("0P000168Z7", session=session)
# #fund.downloadDocument("fr","PRIIP KID","fr")
# print(fund.nav(start_date, end_date))