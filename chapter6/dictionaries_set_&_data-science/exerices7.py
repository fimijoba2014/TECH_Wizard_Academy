def word_count(text):
    counts = {}
    for word in text.lower().split():
      counts[word] = counts.get(word,0) + 1
    return counts
print(word_count('python is fun and powerful'))

print()
print()

def most_common_word(counts):
    return max(counts, key = counts.get)
counts = word_count('data science is fun science')
print(most_common_word(counts))