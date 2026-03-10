from datetime import date

CHALLENGES = [
    {
        "id": "ch_geo",
        "title": "World Geography Blitz 🌍",
        "desc": "5 rapid-fire questions about world capitals, continents, and landmarks.",
        "category": "knowledge",
        "coins": 60,
        "type": "quiz",
        "qs": [
            {"q":"What is the capital of Australia?",           "opts":["Sydney","Melbourne","Canberra","Perth"],        "ans":"Canberra"},
            {"q":"Which is the world's largest ocean?",         "opts":["Atlantic","Indian","Arctic","Pacific"],         "ans":"Pacific"},
            {"q":"In which country is the Eiffel Tower?",       "opts":["Italy","Spain","France","Germany"],             "ans":"France"},
            {"q":"What is the longest river in the world?",     "opts":["Amazon","Nile","Yangtze","Mississippi"],        "ans":"Nile"},
            {"q":"Which continent has the most countries?",     "opts":["Asia","Americas","Europe","Africa"],            "ans":"Africa"},
        ],
    },
    {
        "id": "ch_ds",
        "title": "Data Science Daily 📊",
        "desc": "Test your Python, ML, and statistics knowledge with today's challenge.",
        "category": "knowledge",
        "coins": 80,
        "type": "quiz",
        "qs": [
            {"q":"Which Python library is best for data frames?",            "opts":["NumPy","Pandas","Matplotlib","Flask"],           "ans":"Pandas"},
            {"q":"What does overfitting mean?",                              "opts":["Model too simple","Model memorises training data","Model fast","Model accurate"],"ans":"Model memorises training data"},
            {"q":"What does API stand for?",                                 "opts":["Application Programming Interface","Automated Process Input","Advanced Python Integration","Application Process Interface"],"ans":"Application Programming Interface"},
            {"q":"What is the output of len([1,2,3]) in Python?",           "opts":["2","3","4","1"],                                 "ans":"3"},
            {"q":"Which algorithm is for classification AND regression?",    "opts":["K-Means","Decision Tree","PCA","DBSCAN"],        "ans":"Decision Tree"},
        ],
    },
    {
        "id": "ch_math",
        "title": "Speed Math Sprint ⚡",
        "desc": "5 mental math challenges. Think fast — every second counts!",
        "category": "challenge",
        "coins": 100,
        "type": "quiz",
        "qs": [
            {"q":"What is 17 × 8?",          "opts":["126","136","146","156"], "ans":"136"},
            {"q":"What is 144 ÷ 12?",         "opts":["10","11","12","13"],    "ans":"12"},
            {"q":"What is 25% of 320?",       "opts":["60","70","80","90"],    "ans":"80"},
            {"q":"What is 2 to the power 8?", "opts":["128","256","512","64"], "ans":"256"},
            {"q":"What is √225?",             "opts":["13","14","15","16"],    "ans":"15"},
        ],
    },
    {
        "id": "ch_code",
        "title": "Coding Concepts 💻",
        "desc": "CS fundamentals — data structures, complexity, and developer tools.",
        "category": "challenge",
        "coins": 90,
        "type": "quiz",
        "qs": [
            {"q":"Time complexity of binary search?",     "opts":["O(n)","O(log n)","O(n²)","O(1)"],          "ans":"O(log n)"},
            {"q":"Which structure uses LIFO order?",      "opts":["Queue","Stack","Heap","Tree"],              "ans":"Stack"},
            {"q":"What does 'git commit' do?",            "opts":["Push to remote","Save to local repo","Merge branches","Clone repo"],"ans":"Save to local repo"},
            {"q":"What does HTML stand for?",             "opts":["HyperText Markup Language","High Transfer Markup Language","HyperText Management Logic","HyperText Module Language"],"ans":"HyperText Markup Language"},
            {"q":"Which is NOT a Python data type?",      "opts":["list","tuple","pointer","dict"],            "ans":"pointer"},
        ],
    },
    {
        "id": "ch_caption",
        "title": "Caption This! 🎨",
        "desc": "Write the wittiest, most creative caption for today's quirky scenario.",
        "category": "creative",
        "coins": 75,
        "type": "text",
        "prompt": "A cat is sitting at a laptop at 3 AM with a cup of coffee and a very serious expression. What is it working on? Write a funny, creative caption in 1–2 sentences.",
    },
    {
        "id": "ch_wellness",
        "title": "Daily Reflection 🧘",
        "desc": "A 2-minute mindfulness challenge. Take a breath and reflect.",
        "category": "fitness",
        "coins": 50,
        "type": "text",
        "prompt": "Take 2 minutes to breathe slowly. Then write 2–3 sentences about ONE thing you are genuinely grateful for today and exactly why it matters to you.",
    },
]

CAT = {
    "knowledge": {"emoji":"🧠","pill":"pill-k", "label":"Knowledge"},
    "creative":  {"emoji":"🎨","pill":"pill-c", "label":"Creative"},
    "challenge": {"emoji":"⚡","pill":"pill-ch","label":"Challenge"},
    "fitness":   {"emoji":"💪","pill":"pill-f", "label":"Wellness"},
}

def today_challenges(n=3):
    seed = date.today().toordinal()
    return [CHALLENGES[(seed + i) % len(CHALLENGES)] for i in range(n)]

def by_id(cid):
    return next((c for c in CHALLENGES if c["id"] == cid), None)
