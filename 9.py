import math

try:
    sentence = input("Enter a sentence: ")

    # Split sentence into words
    words = sentence.split()

    unique_words = set(words)

    print("\nUnique Words:")
    for word in sorted(unique_words):
        print(word)

    total = len(unique_words)

    print("\nTotal Unique Words:", total)
    print("Square of Total Unique Words:", math.pow(total, 2))

except Exception as e:
    print("Error:", e)