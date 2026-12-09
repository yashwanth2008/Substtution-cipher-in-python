# Monoalphabetic Substitution Cipher Cracker (Hill Climbing)

A Python cryptanalysis tool that automatically breaks monoalphabetic substitution ciphers without knowing the encryption key, using **N-gram frequency analysis (quadgrams)** and **Hill Climbing with Random Restarts**.

## How It Works

1. **Statistical Language Model (`calculate_logs`):**
   * Trains on a large English text corpus (*Great Expectations* by Charles Dickens) to calculate the log-probabilities (\(\log_{10}\)) of 4-letter sequences (**quadgrams**).
   * Assigns a floor penalty score to unseen quadgrams so unlikely letter combinations are heavily penalized.
2. **Fitness Scoring (`score`):**
   * Evaluates how "English-like" a candidate decryption is by summing the log-probabilities of all quadgrams in the text.
3. **Hill Climbing (`hill_climb`):**
   * Starts with a random 26-letter key and repeatedly swaps two random letters.
   * Keeps swaps that improve the quadgram score until `max_idle` consecutive attempts fail to find a better key.
4. **Random Restarts (`random_restarts`):**
   * Repeats the hill-climbing process from multiple fresh random starting keys to avoid getting trapped in local maxima.

## Project Structure

```text
substitution cipher in python/
├── Hill_climbing.py        # Main cipher solver and quadgram trainer
├── greatexpectations.txt   # Training corpus (auto-downloaded or placed manually)
└── README.md               # Project documentation
