"""Questions for the PostgreSQL 18.7 PDF. Answers fixed before parsing."""

# "pages" = page index in the file (187), not the printed number (148).
PDF_SHA256 = "58311c9709cf28503cd9f58b85f3918d643b81d1503aeecbe96d0ebb1c175ca8"

PDF_QUESTIONS = [
    {
        "q": "How many columns can one table have?",
        "answer": "1,600",
        "pages": [3119],
    },
    {
        "q": "What is the biggest number I can store in a bigint column?",
        "answer": "+9223372036854775807",
        "pages": [188],
    },
    {
        "q": "Is there a short name for the time with time zone type?",
        "answer": "timetz",
        "pages": [188],
    },
    {
        "q": "What is the latest date the date type can hold?",
        "answer": "5874897 AD",
        "pages": [199],
    },
    {
        "q": "How many clients can connect to the database at the same time?",
        "answer": None,
        "pages": [],
    },
]