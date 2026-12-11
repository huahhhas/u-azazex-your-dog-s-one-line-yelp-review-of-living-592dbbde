import os

LINE = "★★☆☆☆ Dinner 11 minutes late, the ball throw was a lie, bath was an ambush — but he shares fries and cries into my fur at 2am, so actually 5 stars, I live here."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
