# Scheduled for Never: entry for u-geanvitor1-cat-s-out-of-office-aa7fccc5.
# Brief: one short funny line, the out-of-office auto-reply a cat sets up
# while its owner is on vacation; judged on subject fit, funniness, cat
# voice over generic office worker, punch, and freshness.
import os

TEXT = 'Thank you for your email. My human is on vacation and left me in charge, so your message has been reviewed, sat on, and scheduled for never — unless it contains tuna.'

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)
