from itertools import permutations
import random

word = "instagram"
letters = list(word.lower())

# Generate all unique anagrams (181,440 for "instagram")
unique_anagrams = {''.join(p) for p in permutations(letters)}
total = len(unique_anagrams)

# Sample 20 to display
sample = random.sample(sorted(unique_anagrams), 20)

print(f"Word: {word}")
print(f"Length: {len(word)} letters")
print(f"Total unique anagrams: {total}\n")
print("Sample anagrams (20):")
for s in sample:
    print(s)

# Helper: find real-word anagrams if you have a wordlist file
def find_dictionary_anagrams(wordlist_path):
    """Return list of anagrams of word that appear in the given wordlist file.
       The wordlist should contain one word per line.
    """
    found = []
    try:
        with open(wordlist_path, 'r', encoding='utf-8', errors='ignore') as f:
            words = {line.strip().lower() for line in f if line.strip()}
        for a in unique_anagrams:
            if a in words:
                found.append(a)
    except FileNotFoundError:
        raise FileNotFoundError(f"Wordlist file not found: {wordlist_path}")
    return sorted(found)
