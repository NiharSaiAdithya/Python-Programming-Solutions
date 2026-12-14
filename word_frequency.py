from collections import Counter

sentence = "python is simple and python is versatile"
counts = Counter(sentence.lower().split())

for word, count in sorted(counts.items()):
    print(f"{word}: {count}")
