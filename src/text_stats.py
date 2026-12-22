def word_counts(sentence):
    counts = {}
    words = sentence.split()
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts
def top_words(sentence, n):
    counts = word_counts(sentence)
    ranked = sorted(counts.items(), key=lambda pair: pair[1], reverse=True)
    return ranked[:n]

def likes_per_user(records):
    totals = {}
    for record in records:
        user = record["user"]
        totals[user] = totals.get(user, 0) + record["likes"]
    return totals
def dedupe(items):
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


print(dedupe(["python", "sql", "python", "data", "sql", "python"]))