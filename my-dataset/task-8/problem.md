# Task 8: Autocomplete System

## Problem

Design an autocomplete system that suggests the top 3 most frequent sentences based on the current input prefix.

### Features:

- Initialize with:
  - List of sentences
  - Corresponding usage frequency

- For each character input:
  - Return top 3 matching sentences
  - Sort by:
    1. Highest frequency
    2. Lexicographical order (if tie)

- Special character:
  - '#' indicates end of sentence
  - Save current input into system

---

## Example

Input:
AutocompleteSystem(
  ["i love you", "island", "ironman", "i love leetcode"],
  [5, 3, 2, 2]
)

input('i') → ["i love you", "island", "i love leetcode"]  
input(' ') → ["i love you", "i love leetcode"]  
input('a') → []  
input('#') → []

---

## Constraints

- 1 ≤ number of sentences ≤ 1000
- Sentence length ≤ 100