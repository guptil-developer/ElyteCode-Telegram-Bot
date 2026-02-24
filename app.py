import time, asyncio, feedparser, re
from telegram import Bot

TOKEN = ""
BOT_USERNAME = ""
GROUP_CHAT_ID = ""


# Google News RSS feed for AI
rss_url = "https://news.google.com/rss/search?q=artificial+intelligence&hl=en-GB&gl=GB&ceid=GB:en"


def clean_title(title):
    return re.sub(r'\s*-\s*[^\s]+\.[^\s]+$', '', title)


async def send_ai_message():
    time.sleep(3)  # delay before sending message

    # Parse RSS feed
    feed = feedparser.parse(rss_url)
    entries = feed.entries[:3]  # top 3 news

    if not feed.entries:
        news_text = "No AI news found today."
    else:

        news_text = "🤖 Good morning, ElyteCode Society.\nHere are the most important AI news stories from the last 24 hours:\n\n⸻\n"
        for i, entry in enumerate(entries, start=1):
            title = entry.get("title", "No title")
            link = entry.get("link", "")
            title_clean = clean_title(title)
            bold_title = f"*{title_clean}*"

            news_text += f"🧠 {i}. {bold_title}\n🔗 [Read more]({link})\n\n"

        news_text += "See you tomorrow morning – your ElyteCode. 💼🤖"

    bot = Bot(TOKEN)
    await bot.send_message(
        chat_id=GROUP_CHAT_ID,
        text=news_text,
        parse_mode='Markdown',
    )

    print("Latest AI news sent!")

if __name__ == '__main__':
    asyncio.run(send_ai_message())
