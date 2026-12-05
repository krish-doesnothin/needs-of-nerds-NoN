from courses.content.base import chapter as C, course

COURSE = course(
    "dsa", "Data Structures and Algorithms", "technical", "Intermediate", "DSA", "#9B5CFF", 30,
    "Think in complexity, not just syntax.",
    "Data structures and algorithms decide whether a program scales. This course teaches Big O "
    "reasoning, arrays, stacks, queues, hash maps, trees, graphs, sorting and dynamic programming. "
    "Examples use Python-style pseudocode that translates to any language.",
    [
        C(
            "Complexity and Big O", "b",
            "Estimate time complexity of loops; Compare O(1), O(log n), O(n) and O(n²); Reason about space",
            "Big O describes how runtime grows as input size grows, ignoring constants. A single loop over n items is O(n), nested loops over the same input are O(n²), and halving the search space each step is O(log n). Space complexity counts extra memory the algorithm allocates.",
            "def count_pairs(values):\n    total = 0\n    for a in values:          # n times\n        for b in values:      # n times each → O(n^2)\n            total += a * b\n    return total\n\nprint(count_pairs([1, 2, 3]))",
            "18",
            syntax='O(1)  constant\nO(log n)  halving\nO(n)  single pass\nO(n log n)  efficient sort\nO(n^2)  nested loops',
            real="An O(n²) duplicate check on 100,000 rows locks a database; a hash set makes it O(n).",
            mistakes="Assuming a fast language makes O(n²) acceptable; Counting constants as complexity instead of growth",
            notes="Big O is about growth, not exact timings; measure when the constants matter.",
            terms="Time complexity: how operations grow with input; Space complexity: extra memory used",
            quiz="""
Which is fastest for large n?|O(1);O(n);O(n²);O(2^n)|0|Constant time does not grow.|Complexity
What does O(n²) usually indicate?|Nested loops over the input;A single pass;Binary search;Constant work|0|Each element touches every other.|Complexity
""",
        ),
        C(
            "Arrays, Strings and Two Pointers", "b",
            "Traverse arrays in one pass; Use two pointers to reduce work; Handle indexes carefully",
            "Arrays give O(1) random access and strings are arrays of characters. Many problems that look quadratic become linear with two pointers moving inward or in the same direction. Always reason about empty inputs and off-by-one errors.",
            "def is_palindrome(text):\n    left, right = 0, len(text) - 1\n    while left < right:\n        if text[left] != text[right]:\n            return False\n        left += 1\n        right -= 1\n    return True\n\nprint(is_palindrome(\"level\"), is_palindrome(\"nerd\"))",
            "True False",
            syntax='left, right = 0, len(items) - 1\nwhile left < right:\n    ...\n    left += 1\n    right -= 1',
            real="A log matcher finds a matching pair of timestamps with two pointers instead of nested loops.",
            mistakes="Forgetting to move a pointer and looping forever; Ignoring case and spaces in string comparisons",
            notes="Two pointers usually requires sorted or symmetric data; otherwise sort first.",
            terms="Two pointers: maintaining two indexes to scan efficiently; In-place: modifying the input without extra memory",
            quiz="""
How fast is array index access?|O(1);O(n);O(log n);O(n²)|0|Direct offset access.|Arrays
Why use two pointers?|To reduce nested work to a single pass;To sort faster;To add memory;To avoid loops|0|They eliminate redundant scanning.|Techniques
""",
        ),
        C(
            "Stacks, Queues and Hash Maps", "i",
            "Choose stacks for nesting; Use queues for order; Use hash maps for O(1) lookups",
            "A stack is last in, first out and shines for nesting problems such as brackets or undo history. A queue is first in, first out and models scheduling. A hash map turns a linear search into an average O(1) lookup, at the cost of memory.",
            "def balanced(text):\n    pairs = {')': '(', ']': '[', '}': '{'}\n    stack = []\n    for char in text:\n        if char in \"([{\":\n            stack.append(char)\n        elif char in pairs:\n            if not stack or stack.pop() != pairs[char]:\n                return False\n    return not stack\n\nprint(balanced(\"([])\"), balanced(\"(]\"))",
            "True False",
            syntax='stack = []\nstack.append(x)\nstack.pop()\n\nfrom collections import deque\nqueue = deque()\nqueue.popleft()\n\nseen = {}\nseen[key] = value',
            real="Browsers use a stack for back navigation and a queue for the event loop.",
            mistakes="Using list.pop(0) as a queue and paying O(n); Assuming hash map order is meaningful",
            notes="Hash maps degrade to O(n) with terrible hashing; that is rare in practice.",
            terms="LIFO: last in, first out, used by stacks; Hash map: a key-value store with hashed lookup",
            quiz="""
Which structure is LIFO?|Stack;Queue;Set;Map|0|The last item leaves first.|Stacks
What is average lookup cost in a hash map?|O(1);O(n);O(log n);O(n²)|0|Hashing finds the bucket directly.|Hash maps
""",
        ),
        C(
            "Trees and Graphs", "i",
            "Traverse trees with recursion and queues; Explore graphs with BFS and DFS; Detect cycles",
            "A tree is a connected acyclic graph with a root; a binary search tree keeps smaller values left and larger right. Depth-first search uses a stack or recursion, while breadth-first search uses a queue and finds shortest paths in unweighted graphs.",
            "from collections import deque\n\nclass Node:\n    def __init__(self, value):\n        self.value = value\n        self.left = None\n        self.right = None\n\ndef inorder(node):\n    if node is None:\n        return []\n    return inorder(node.left) + [node.value] + inorder(node.right)\n\ndef bfs(graph, start):\n    seen, queue = {start}, deque([start])\n    while queue:\n        node = queue.popleft()\n        for neighbour in graph[node]:\n            if neighbour not in seen:\n                seen.add(neighbour)\n                queue.append(neighbour)\n    return seen\n\nroot = Node(2)\nroot.left, root.right = Node(1), Node(3)\nprint(inorder(root), bfs({\"a\": [\"b\"], \"b\": [\"a\"]}, \"a\"))",
            "[1, 2, 3] {'a', 'b'}",
            syntax='def dfs(node):\n    if not node:\n        return\n    dfs(node.left)\n\nqueue = deque([start])\nwhile queue:\n    node = queue.popleft()',
            real="A file tree is traversed with DFS, while a social network finds degrees of separation with BFS.",
            mistakes="Recursing without a base case and hitting the recursion limit; Marking nodes after enqueueing instead of before, causing duplicates",
            notes="BFS finds the shortest path in unweighted graphs; DFS uses less memory on deep graphs.",
            terms="Tree: acyclic connected graph with a root; BFS: level-by-level traversal using a queue",
            quiz="""
Which traversal uses a queue?|BFS;DFS;Inorder;Postorder|0|Breadth-first processes level by level.|Graphs
What is a tree?|An acyclic connected graph;A cycle;A sorted array;A hash map|0|No cycles, one root.|Trees
""",
        ),
        C(
            "Sorting, Searching and Dynamic Programming", "a",
            "Compare sorting algorithms; Use binary search on sorted data; Solve overlapping subproblems with DP",
            "Sorting ranges from O(n²) bubble sort to O(n log n) merge sort. Binary search halves a sorted range each step for O(log n) lookups. Dynamic programming stores results of overlapping subproblems, turning exponential recursion into polynomial time.",
            "def binary_search(values, target):\n    low, high = 0, len(values) - 1\n    while low <= high:\n        mid = (low + high) // 2\n        if values[mid] == target:\n            return mid\n        if values[mid] < target:\n            low = mid + 1\n        else:\n            high = mid - 1\n    return -1\n\ndef fib(n, memo=None):\n    memo = memo or {0: 0, 1: 1}\n    if n not in memo:\n        memo[n] = fib(n - 1, memo) + fib(n - 2, memo)\n    return memo[n]\n\nprint(binary_search([1, 3, 5, 7], 5), fib(10))",
            "2 55",
            syntax='merge sort: divide, sort halves, merge → O(n log n)\nbinary search: low, high, mid → O(log n)\nDP: memo[n] = f(memo, n - 1) + f(memo, n - 2)',
            real="A leaderboard caches Fibonnaci-like growth metrics with memoisation instead of recomputing.",
            mistakes="Binary searching unsorted data; Building a DP table without identifying the recurrence first",
            notes="Prefer built-in sort unless you need a specific property such as stability or partial sorting.",
            terms="Binary search: halving a sorted range; Memoisation: caching subproblem results",
            quiz="""
Which sort is O(n log n)?|Merge sort;Bubble sort;Insertion sort;Selection sort|0|Divide and conquer sorts are n log n.|Sorting
What does memoisation improve?|Repeated subproblem cost;Memory only;Readability only;Sorting order|0|Cached results avoid recomputation.|DP
""",
        ),
    ],
    comment="# ",
)
