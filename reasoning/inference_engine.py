
def analyze_answer(answer, keywords):
    answer = answer.lower()

    facts = []

    # Tahap 1: Mengumpulkan fakta
    for keyword in keywords:
        if keyword.lower() in answer:
            facts.append(keyword)

    # Tahap 2: Menjalankan aturan Forward Chaining
    results = []

    if len(facts) >= 2:
        results.append("R01")

    if len(answer.split()) >= 30:
        results.append("R02")

    if any(word in answer for word in [
        "pertama", "kemudian", "selanjutnya", "terakhir"
    ]):
        results.append("R03")

    if any(word in answer for word in [
        "contohnya", "misalnya", "pernah", "pengalaman"
    ]):
        results.append("R04")

    return facts, results
