import requests
from datetime import datetime, timedelta

API_KEY = 'api_live_KuFcXs4mEKht5w64mmlxcosTDTswJGlOKZFHHMeQOr8wCn9lZ1UcXPZHyS'

def get_automotive_news():
    last_week_start = (datetime.now() - timedelta(days=7)).strftime('%Y-%m-%d')
    url = "https://api.apitube.io/v1/news/everything"
    params = {
        "category": "automotive",
        "source.country.code": "de",
        "from": last_week_start,
        "api_key": API_KEY,
        "per_page": 20
    }
    response = requests.get(url, params=params)
    if response.status_code == 200:
        return response.json()
    else:
        return None

if __name__ == '__main__':
    news = get_automotive_news()
    if news:
        for article in news.get('articles', []):
            print(article['title'])
            print(article['url'])
            print()
    else:
        print("Fehler beim Abrufen der News")

def format_summary(news_json):
    summary = "Automotive News der letzten Woche:\n\n"
    for article in news_json.get('articles', []):
        summary += f"- {article['title']}\n  {article.get('description', '')}\n  Quelle: {article['url']}\n\n"
    return summary
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

SMTP_SERVER = 'smtp-relay.brevo.com'
SMTP_PORT = 587
SMTP_USER = '96ba0f001@smtp-brevo.com'
SMTP_PASSWORD = 'S25AqPfUTQzHBbjL'

def send_email(body):
    msg = MIMEMultipart()
    msg['From'] = SMTP_USER
    msg['To'] = SMTP_USER
    msg['Subject'] = "Wöchentliche Automotive News"

    msg.attach(MIMEText(body, 'plain'))

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(SMTP_USER, SMTP_PASSWORD)
        server.send_message(msg)

if __name__ == '__main__':
    news = get_automotive_news()
    if news:
        body = format_summary(news)
        send_email(body)
        print("Email erfolgreich versendet!")
    else:
        print("Fehler beim Abrufen der News")

