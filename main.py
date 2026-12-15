import os

LINE = "Sorry, 23 minutes late for 9:00. I left when Dad's analog kitchen clock said 8:50. He took its battery out in March; a stopped clock is right twice a day, just not when I left."

assert LINE.isascii()
assert len(LINE) <= 180

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="ascii", newline="") as f:
    f.write(LINE)

with open("/output/entry.txt", "r", encoding="ascii", newline="") as f:
    assert f.read() == LINE

print(LINE)
