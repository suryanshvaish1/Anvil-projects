Task: Design In-Memory File System

Implement a class:

FileSystem()

Methods:

ls(path: str) -> List[str]
- If path is a file → return [file_name]
- If directory → return sorted list of contents

mkdir(path: str)
- Create directory (including parents if needed)

addContentToFile(filePath: str, content: str)
- Append content to file
- Create file if it doesn't exist

readContentFromFile(filePath: str) -> str
- Return file content

Rules:
1. Root is "/"
2. Paths are always valid
3. Directory and file names are lowercase
4. File content should append, not overwrite