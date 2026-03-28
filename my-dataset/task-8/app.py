class TrieNode:
    def __init__(self):
        self.children = {}
        self.counts = {}
        self.is_end = False


class AutocompleteSystem:

    def __init__(self, sentences, times):
        self.root = TrieNode()
        self.curr_node = self.root
        self.curr_input = ""

        for s, t in zip(sentences, times):
            self._add_sentence(s, t)

    def _add_sentence(self, sentence, count):
        node = self.root
        for ch in sentence:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
            node.counts[sentence] = node.counts.get(sentence, 0) + count
        node.is_end = True

    def input(self, c: str):
        results = []

        if c == "#":
            self._add_sentence(self.curr_input, 1)
            self.curr_input = ""
            self.curr_node = self.root
            return results

        self.curr_input += c

        if self.curr_node and c in self.curr_node.children:
            self.curr_node = self.curr_node.children[c]

            # sort by frequency desc, then lexicographically
            candidates = self.curr_node.counts
            sorted_sentences = sorted(
                candidates.keys(),
                key=lambda x: (-candidates[x], x)
            )

            return sorted_sentences[:3]
        else:
            self.curr_node = None
            return []