class Node:
    def __init__(self):
        self.children = {}
        self.content = ""
        self.is_file = False


class FileSystem:

    def __init__(self):
        self.root = Node()

    def _traverse(self, path: str):
        curr = self.root
        if path == "/":
            return curr

        parts = path.split("/")
        for name in parts:
            if not name:
                continue
            if name not in curr.children:
                curr.children[name] = Node()
            curr = curr.children[name]

        return curr

    def ls(self, path: str):
        curr = self._traverse(path)

        if curr.is_file:
            return [path.split("/")[-1]]

        return sorted(curr.children.keys())

    def mkdir(self, path: str):
        self._traverse(path)

    def addContentToFile(self, filePath: str, content: str):
        curr = self._traverse(filePath)
        curr.is_file = True
        curr.content += content

    def readContentFromFile(self, filePath: str):
        curr = self._traverse(filePath)
        return curr.content