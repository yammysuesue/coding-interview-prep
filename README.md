# Algorithms in Python

My [NeetCode](https://neetcode.io/) practice notebook. I compare approaches to the same problem and track what each one costs in time and memory.

## Arrays and hashing

| Problem | Approach | Time | Extra space |
| --- | --- | --- | --- |
| [Contains Duplicate](Data%20Structures%20%26%20Algorithms/duplicate-integer/submission-0.py) | Stop when a value is already in the set | O(n) expected | O(n) |
| [Valid Anagram](Data%20Structures%20%26%20Algorithms/is-anagram/submission-0.py) | Compare two frequency counters | O(n + m) expected | O(k) |
| [Valid Anagram](Data%20Structures%20%26%20Algorithms/is-anagram/submission-1.py) | Sort both strings | O(n log n + m log m) | O(n + m) |
| [Valid Anagram](Data%20Structures%20%26%20Algorithms/is-anagram/submission-3.py) | Count once, then decrement | O(n + m) expected | O(k) |

Here n and m are input lengths and k is the number of distinct characters. Hash table estimates assume average constant-time lookups.

**Why count instead of sorting?** Anagrams preserve character frequencies. After checking equal lengths, decrementing a single frequency table lets me reject a string as soon as a character is missing or overused.

## Submission history

[Browse all submissions](Data%20Structures%20%26%20Algorithms/). NeetCode sync preserves individual attempts. The table highlights distinct approaches.
