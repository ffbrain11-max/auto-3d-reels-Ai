import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime

URL = "https://trends.google.com/trending/rss?geo=IN"

def get_trends():
    try:
        request = urllib.request.Request(
            URL,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        with urllib.request.urlopen(request, timeout=20) as response:
            data = response.read()

        root = ET.fromstring(data)
        topics = []

        for item in root.findall(".//item"):
            title = item.findtext("title")
            if title:
                topics.append(title.strip())

        with open("daily_topics.txt", "w", encoding="utf-8") as file:
            file.write("DAILY TRENDING TOPICS\n")
            file.write(datetime.now().strftime("%Y-%m-%d") + "\n\n")

            for number, topic in enumerate(topics[:30], 1):
                file.write(f"{number}. {topic}\n")

        print(f"Successfully collected {len(topics[:30])} topics.")

    except Exception as error:
        print("Research error:", error)

if __name__ == "__main__":
    get_trends()
