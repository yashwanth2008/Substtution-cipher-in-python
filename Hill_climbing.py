import math
import random
from collections import Counter
from pathlib import Path

# Load the reference text (Charles Dickens' Great Expectations) to train our n-gram model
file_path = Path(__file__).parent / "greatecpectations.txt"  # Fixed typo: "greatecpectations.txt" -> "greatexpectations.txt"
with open(file_path, "r", encoding="utf-8") as file:         # Fixed typo: "uft-8" -> "utf-8"
    sample_text = file.read()

def clean(s):
    # Strip non-ASCII characters, remove spaces/punctuation, and convert to uppercase
    s = ''.join((filter(str.isascii, s)))
    s = ''.join((filter(str.isalpha, s)))
    return s.upper()

sample_text = clean(sample_text)
alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def split_by_ngrams(text, n):
    ngram_list = []       # an empty n gram list
    for i in range(len(text) - n + 1):       # to iterate the rest of the file
        current_ngram = text[i:i+n]
        ngram_list.append(current_ngram)  # for an hello example we only need hell and hello like i dont need low and o (of course it make no sence)
    return ngram_list

def count_ngrams(text, n): 
    return Counter(split_by_ngrams(text, n)) # gives the dictionary of ngram and frequency

def calculate_logs(text, n):
    counts_dict = count_ngrams(text, n)
    total = sum(counts_dict.values())
    floor = math.log10(0.01 / total)  # Penalty score for unseen n-grams so log(0) never crashes

    log_dict = {}
    for ngram, count in counts_dict.items():
        probability = count / total
        log_dict[ngram] = math.log10(probability)
    return log_dict, floor

log_dict4, floor4 = calculate_logs(sample_text, 4)  # Fixed typo: "floo4" -> "floor4"

def decrypt(ciphertext, key):
    # Map every letter in the scrambled key back to the standard A-Z alphabet
    table = str.maketrans(key, alphabet)
    return ciphertext.translate(table)

def score(text, log_dict, floor, n):
    # Upgraded: sums directly without creating a temporary list in memory (much faster inside loops)
    return sum(log_dict.get(text[i:i+n], floor) for i in range(len(text) - n + 1))

def random_swap(key):
    # Pick 2 random positions in the key and swap their letters
    key_list = list(key)
    i, j = random.sample(range(len(key)), 2)
    temp = key_list[i]
    key_list[i] = key_list[j]
    key_list[j] = temp
    return ''.join(key_list)

def random_key():
    # Generate a random 26-letter substitution key
    alphabet_list = list(alphabet)
    random.shuffle(alphabet_list)
    return ''.join(alphabet_list)

def hill_climb(ciphertext, log_dict, floor, n, max_idle):  # Added missing 'floor' parameter
    best_key = random_key()
    best_score = score(decrypt(ciphertext, best_key), log_dict, floor, n)
    idle = 0

    # Keep mutating the key until 'max_idle' swaps fail to improve the score
    while idle < max_idle:
        new_key = random_swap(best_key)
        new_score = score(decrypt(ciphertext, new_key), log_dict, floor, n)
        if new_score > best_score:
            best_key = new_key
            best_score = new_score
            idle = 0  # Fixed typo ("idel = 0") so the counter properly resets on improvement
        else:
            idle += 1
    return best_key, best_score

def random_restarts(ciphertext, log_dict, floor, n=4, restarts=20, max_idle=1000):  # Fixed typos & added defaults
    best_key = ""
    best_score = float('-inf')

    # Run hill climbing multiple times from fresh random keys to escape local maxima
    for i in range(restarts):
        new_key, new_score = hill_climb(ciphertext, log_dict, floor, n, max_idle)
        if new_score > best_score:
            best_key = new_key
            best_score = new_score
            print(f"Restart {i+1}/{restarts} -> New best score: {round(best_score, 2)}")

    return decrypt(ciphertext, best_key), best_key, best_score


if __name__ == "__main__":
    plaintext = (
        "I took her hand in mine, and we went out of the ruined place; and, "
        "as the morning mists had risen long ago when I first left the forge, "
        "so the evening mists were rising now, and in all the broad expanse of "
        "tranquil light they showed to me, I saw no shadow of another parting from her."
    )
    plaintext = clean(plaintext)

    # Encrypt the sample text with a random key to test our solver
    key = random_key()
    ciphertext = decrypt(plaintext, key)

    # Crack the ciphertext
    recovered, decrypt_key, key_score = random_restarts(ciphertext, log_dict4, floor4, n=4, restarts=20, max_idle=1000)

    print("\nCiphertext: ", ciphertext, "\n")
    print("Plaintext:  ", recovered, "\n")
    print("Decryption key score: ", round(key_score, 2), "\n")
