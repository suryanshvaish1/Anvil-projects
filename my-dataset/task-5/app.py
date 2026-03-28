class AutocompleteSystem:
    def __init__(self, sentences, times):
        # sentence → frequency
        self.freq = {}
        for s, t in zip(sentences, times):
            self.freq[s] = t

        self.current = ""

    def input(self, c: str):
        # End of sentence
        if c == '#':
            self.freq[self.current] = self.freq.get(self.current, 0) + 1
            self.current = ""
            return []

        # Build prefix
        self.current += c

        # Collect matching sentences
        matches = [
            sentence for sentence in self.freq
            if sentence.startswith(self.current)
        ]

        # Sort by:
        # 1. Highest frequency first
        # 2. Lexicographically smallest first
        matches.sort(key=lambda x: (-self.freq[x], x))

        return matches[:3]