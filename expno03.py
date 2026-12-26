def duplicate_words(sentence):
    words = sentence.split()
    found = False

    print("Words with duplicate letters:")
    for word in words:
        if len(word) != len(set(word)):
            print(word)
            found = True

    if not found:
        print("No words with duplicate letters found.")

sentence = input("Enter a sentence: ")
duplicate_words(sentence)
