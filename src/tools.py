# The words and real output on the repos' GitHub preview images (social.py). The profile banners are
# in banners.py.
# (frame, repo, number, line one, accent, footer, terminal lines, red words, alt). social.py draws
# each repo's GitHub preview image from the same entries.
TOOLS = [
    ("scan", "live-scan", "04", "Watch it", "read.", "LIVE-SCAN",
         ["$ scan iana.org",
          "https        yes",
          "phone view   yes",
          "title        35 characters",
          "size         6,253 bytes",
          "done in 0.32 s"],
         ["yes", "done"],
         "live-scan, open source: type a website, watch it read"),

    ("facts", "facts", "05", "Say it", "once.", "FACTS",
         ["$ facts check",
          'faq.html  "candles start at $15"',
          '  but facts.json says "18"',
          'about.html  "Phone: 415.555.0100"',
          '  but facts.json says "415 555 0134"',
          "3 problems found. 6 statements agree."],
         ["$15", "415.555.0100", "3 problems"],
         "facts, open source: write each fact once, find every page that says something different"),

    ("fetch", "safe-fetch", "06", "Doors stay", "shut.", "SAFE-FETCH",
         ["$ node example.mjs",
          "ok       200  https://www.iana.org/",
          "refused  127.0.0.1         invalid_url",
          "refused  2130706433        invalid_url",
          "refused  0x7f000001        invalid_url",
          "refused  127.0.0.1.nip.io  blocked_host"],
         ["refused"],
         "safe-fetch, open source: fetch a link a stranger typed, keep your doors shut"),
]
