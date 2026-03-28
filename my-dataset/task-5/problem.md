Task: Design Autocomplete System

Implement a class:

AutocompleteSystem(sentences: List[str], times: List[int])

Methods:

input(c: str) -> List[str]

Rules:
1. Each character is typed one by one
2. When '#' is typed:
   - store current sentence
   - reset input
   - return []
3. For each character input:
   - return top 3 matching sentences
   - match sentences starting with current prefix

Ranking:
1. Higher frequency first
2. If tie → lexicographically smaller first