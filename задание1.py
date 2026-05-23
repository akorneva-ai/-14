text = input().split()
words = {}

for word in text:
    words[word] = text.count(word)

sortes_words = sorted(words.items(), key=lambda x: x[1], reverse=True)

for _, count in sortes_words:
    print(_)
