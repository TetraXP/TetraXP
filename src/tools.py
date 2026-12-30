# Repository, headline lines, terminal output and highlighted strings.
TOOLS = [
    ("facts", "Shop", "checks",
     ["$ facts check",
      "starting-price",
      '  faq.html line 6 says "15"',
      '  facts.json says "18"',
      "3 problems found. 6 statements agree."],
     ['"15"', "3 problems"]),

    ("safe-fetch", "HTTP", "limits",
     ["$ node example.mjs",
      "200 https://example.com/docs",
      "redirects=1 bytes=5 truncated=true"],
     ["bytes=5", "truncated=true"]),
]
