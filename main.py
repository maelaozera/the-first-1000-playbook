import os

PARTS = [
    "Sell a missed-call text-back service to local businesses. ",
    "Day 1: your agent pulls 100 salons, dentists and plumbers ",
    "from Google Maps and drafts a two-line pitch. ",
    "Days 2-3: send 100 short emails and texts. At a 10% reply ",
    "rate that is 10 replies; book 5 calls. ",
    "Day 4: on each call, demo the bot the agent built: it texts ",
    "missed callers back in 30 seconds and books them in. ",
    "Days 5-7: install it and charge $200 setup per client, paid ",
    "by card link before you switch it on. Five clients is $1,000. ",
    "Start-up cost is $0: free tiers and trial credits. Twilio runs ",
    "about $15 a month per client, billed to the client. Card fees ",
    "take about 2.9% plus 30 cents, roughly $30 total, so book a ",
    "sixth client to keep $1,000 after fees. ",
    "Start today: pick one trade, list 20 businesses, and send ",
    "the first 10 messages yourself.",
]


def main():
    os.makedirs("/output", exist_ok=True)
    text = "".join(PARTS)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
