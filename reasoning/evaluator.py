
def evaluate_answer(answer, keywords, results):
    words = answer.lower().split()

    relevance = 100 if "R01" in results else 40
    completeness = 100 if "R02" in results else 40
    structure = 100 if "R03" in results else 40
    example = 100 if "R04" in results else 40

    score = (
        relevance * 0.30
        + completeness * 0.25
        + structure * 0.25
        + example * 0.20
    )

    if score >= 80:
        category = "Sangat Baik"
    elif score >= 60:
        category = "Baik"
    else:
        category = "Perlu Ditingkatkan"

    suggestions = []

    if relevance < 100:
        suggestions.append("Jawaban perlu lebih sesuai dengan pertanyaan.")

    if completeness < 100:
        suggestions.append("Tambahkan informasi agar jawaban lebih lengkap.")

    if structure < 100:
        suggestions.append("Gunakan urutan jawaban yang lebih terstruktur.")

    if example < 100:
        suggestions.append("Berikan contoh atau pengalaman nyata.")

    return {
        "score": round(score, 2),
        "category": category,
        "relevance": relevance,
        "completeness": completeness,
        "structure": structure,
        "example": example,
        "suggestions": suggestions
    }
