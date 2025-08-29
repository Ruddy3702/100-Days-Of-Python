import requests
from datetime import *
from dict_stock import data
from twilio.rest import Client

STOCK = "TSLA"
COMPANY_NAME = "Tesla Inc"
STOCK_API_KEY = "FWC7HNXYL537FWTI"
NEWS_API_KEY = "8a64a64eada5464eac1112709d1255d1"
ACCOUNT_SID = "AC73c57d78c6c38b436d5295c85266a365"
AUTH_TOKEN = "cd3a53392444f86b148c55ea424c88d2"

## STEP 1: Use https://www.alphavantage.co
# When STOCK price increase/decreases by 5% between yesterday and the day before yesterday then print("Get News").
movement = True


stock_params = {
    "symbol" : STOCK,
    "function" : "TIME_SERIES_DAILY",
    "outputsize" : "compact",
    "datatype" : "json",
    "apikey" : STOCK_API_KEY
}

response_stock = requests.get(url= "https://www.alphavantage.co/query", params= stock_params)
response_stock.raise_for_status()
# data = response.json()

today = date.today()
t_minus_1 = today - timedelta(days = 1)
t_minus_2 = today - timedelta(days = 2)

cp1 = float(data["Time Series (Daily)"][str(t_minus_1)]["4. close"])
cp2 = float(data["Time Series (Daily)"][str(t_minus_2)]["4. close"])

change = round((cp1 - cp2)/ cp1 * 100, 2)
up_down = None
if change > 0:
    up_down = "🔼"
elif change < 0:
    up_down = "🔽"
else:
    up_down = "0️⃣"


if abs(change) < 1:
    print("Insignificant Difference")

elif abs(change) > 1:
    news_params = {
       "q" : COMPANY_NAME,
        "searchIn" : "title,description",
        "language" : "en",
        "sortBy" : "popularity",
        "apiKey" : NEWS_API_KEY
    }

    response_news = requests.get(url= "https://newsapi.org/v2/everything", params= news_params)
    response_news.raise_for_status()
    article = response_news.json()["articles"]
    three_articles = article[:3]


# # STEP 3: Use https://www.twilio.com
# Send a seperate message with the percentage change and each article's title and description to your phone number.

    formatted_articles_list = [f"{STOCK}: {up_down}{change} \n{article['title']}. \nBrief: {article['description']}" for article in three_articles]


    client = Client(ACCOUNT_SID, AUTH_TOKEN)

    for article in formatted_articles_list:
        print(article)
        message = client.messages.create(
            body=article,
            from_="+15863004846",
            to="+917738163702"
        )


#Optional: Format the SMS message like this: 
"""
TSLA: 🔺2%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
or
"TSLA: 🔻5%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
"""

