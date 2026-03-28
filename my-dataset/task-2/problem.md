Task: Implement LRU Cache

Implement a class:

LRUCache(capacity: int)

Methods:

get(key: int) -> int
- Return value if key exists
- Otherwise return -1

put(key: int, value: int)
- Insert or update key
- If capacity exceeded, evict least recently used key

Rules:
1. Recently accessed items become most recent
2. Least recently used item is removed first
3. Both operations should be O(1)

Constraints:
- Capacity >= 1
- Keys are integers