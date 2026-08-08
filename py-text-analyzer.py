text = input("Enter a sentence or message: ")

vowels = "aeiouAEIOU"
vowel_count = 0
consonant_count = 0
space_count = 0

for char in text:
    if char in vowels:
        vowel_count += 1
    elif char.isalpha():
        consonant_count += 1
    elif char.isspace():
        space_count += 1

total_chars = len(text)
words_list = text.split()
total_words = len(words_list)

print("--- Analysis Results ---")
print("Total characters:", total_chars)
print("Total words:", total_words)
print("Number of vowels:", vowel_count)
print("Number of consonants:", consonant_count)
print("Number of spaces:", space_count)
