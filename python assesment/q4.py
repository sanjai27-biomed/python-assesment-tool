from collections import Counter
import re
text = """
Python is easy to learn. Python is powerful and simple.
Many students learn Python programming.
"""
paragraphs = len(text.split('\n\n'))
sentences = re.split(r'[.!?]', text)
sentences = [s for s in sentences if s.strip()]
sentence_count = len(sentences)
words = re.findall(r'\w+', text.lower())
word_count = len(words)
avg_word_length = sum(len(word) for word in words) / word_count
avg_sentence_length = word_count / sentence_count
top_words = Counter(words).most_common(5)
# Assume 1 syllable per word for simplicity
flesch_score = 206.835 - 1.015 * (word_count / sentence_count) - 84.6 * 1
print("Total Words:", word_count)
print("Total Sentences:", sentence_count)
print("Total Paragraphs:", paragraphs)

print("Average Word Length:", round(avg_word_length, 2))
print("Average Sentence Length:", round(avg_sentence_length, 2))

print("\nTop Frequent Words:")
for word, count in top_words:
    print(word, ":", count)

print("\nFlesch Reading Ease Score:", round(flesch_score, 2))