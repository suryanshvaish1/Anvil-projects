class TrieNode:
    def __init__(self):
        self.children = {}
        self.counts = {}


class AutocompleteSystem:

    def __init__(self, sentences, times):
        self.root = TrieNode()
        self.curr_node = self.root
        self.curr_input = ""

        for s, t in zip(sentences, times):
            self._add(s, t)

    def _add(self, sentence, count):
        node = self.root
        for ch in sentence:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
            node.counts[sentence] = node.counts.get(sentence, 0) + count

    def input(self, c: str):
        if c == "#":
            self._add(self.curr_input, 1)
            self.curr_input = ""
            self.curr_node = self.root
            return []

        self.curr_input += c

        if self.curr_node and c in self.curr_node.children:
            self.curr_node = self.curr_node.children[c]
            counts = self.curr_node.counts

            res = sorted(
                counts.keys(),
                key=lambda x: (-counts[x], x)
            )
            return res[:3]

        else:
            self.curr_node = None
            return []