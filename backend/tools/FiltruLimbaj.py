def get_bad_words_list() -> list:
    try:
        with open("tools/bad_words.txt", "r", encoding="utf-8") as f:
            english = f.read().splitlines()
    except:
        english = []

    romanian = [
        "pula", "pule", "pulă", "puți", "muie", "mue", "muiere", "fut", "futu", "futut", "futai", "futere",
        "mortii", "mortu", "morti", "mortule", "mortilor", "dracu", "drac", "dracului", "cur", "curva", "curve",
        "curule", "cucoana", "coaie","fraiere", "coaie", "coae", "coi", "bou", "boul", "boule", "porc", "porcule", "porci",
        "nesimtit", "nesimtita", "prost", "proasta", "prostule", "proasto", "prostu", "idiot", "idioata", "idioti",
        "cretin", "cretina", "tampit", "tampita", "handicapat", "handicapata", "dobitoc", "dobitoci", "panarama",
        "panarame", "zdreanta", "zdrele", "zdrență", "fraier", "fraiera", "fraieri", "javra", "javre", "jeg", "jegos",
        "jeguri", "ghertoi", "ghertoita", "scarbos", "scarba", "putoare", "puturos", "hoti", "hot", "hotie",
        "mizerabil", "mizerie", "spalat pe creier", "cocalar", "cocalari", "pitipoanca", "satana", "satanist", "suge",
        "sugi", "suge-o", "sugi-o", "sa te fut", "ma-ta", "mă-ta", "mata", "să mori", "sa mori"
    ]

    return list(set(english + romanian))
