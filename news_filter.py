import requests
from bs4 import BeautifulSoup
from datetime import datetime, timedelta
import pytz

NEWS_BUFFER_MIN = 60
UTC = pytz.utc

# Function to fetch and filter high-impact news events from Forex Factory
def get_forex_factory_news():
    url = "https://www.forexfactory.com/calendar"
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    events = []

    rows = soup.find_all("tr", class_="calendar__row")
    for row in rows:
        impact = row.find("td", class_="impact")
        currency = row.find("td", class_="currency")
        time_cell = row.find("td", class_="time")

        if not impact or not currency or not time_cell:
            continue

        if "High Impact Expected" not in impact.text:
            continue

        try:
            event_time = datetime.strptime(time_cell.text.strip(), "%H:%M")
            event_time = event_time.replace(
                year=datetime.utcnow().year,
                month=datetime.utcnow().month,
                day=datetime.utcnow().day,
                tzinfo=UTC
            )
        except:
            continue

        events.append({
            "currency": currency.text.strip(),
            "time": event_time
        })

    return events

# Function to check if there is a high-impact news event for a currency pair within the buffer time
def news_block(pair, news_events):
    now = datetime.utcnow().replace(tzinfo=UTC)
    base, quote = pair[:3], pair[3:]

    for event in news_events:
        if event["currency"] not in [base, quote]:
            continue

        delta = abs((event["time"] - now).total_seconds()) / 60
        if delta <= NEWS_BUFFER_MIN:
            return True

    return False



