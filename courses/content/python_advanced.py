from courses.content.base import chapter as C

CHAPTERS = [
    C(
        "Advanced OOP", "a",
        "Use dataclasses for data-heavy classes; Implement dunder methods; Design with abstract base classes",
        "Advanced object design replaces boilerplate with dataclasses, gives objects natural behaviour through dunder methods, and defines contracts with abstract base classes. These tools keep classes small, testable and predictable.",
        'from dataclasses import dataclass\n\n@dataclass\nclass Student:\n    name: str\n    xp: int = 0\n\n    def add_xp(self, amount: int) -> None:\n        self.xp += amount\n\nada = Student("Ada", 50)\nada.add_xp(25)\nprint(ada)\nprint(ada.xp)',
        "Student(name='Ada', xp=75)\n75",
        syntax='@dataclass\nclass X:\n    field: int = 0\n\nclass Base(ABC):\n    @abstractmethod\n    def run(self): ...',
        real="Django models, forms and settings objects all rely on dunder methods such as __eq__ and __repr__.",
        mistakes="Writing __eq__ without __hash__ and breaking sets; Using a mutable default list in a dataclass without default_factory",
        notes="Use frozen=True for immutable value objects, and slots=True to reduce memory.",
        terms="Dunder method: a special method with double underscores; Abstract method: a method a subclass must implement",
        tasks="""
basic|Dataclass point|Create a dataclass Point with x and y, then print an instance.||Point(x=1, y=2)|dataclass|Add fields with type hints.
basic|Comparison|Give a class __eq__ so two objects with the same id compare equal.||True|__eq__|Compare the id attributes.
intermediate|Frozen record|Create a frozen dataclass and show that assigning a field raises an error.||FrozenInstanceError|dataclass, frozen|Use frozen=True.
intermediate|Abstract shape|Define an abstract Shape with area() and implement it in Square.||16|ABC, abstractmethod|Subclass must implement area.
advanced|Orderable scores|Implement __lt__ so a list of Score objects sorts by points.||[10, 20, 30]|dunder, sorting|Return self.points < other.points.
""",
        quiz="""
Which decorator generates __init__ and __repr__?|@dataclass;@property;@staticmethod;@total_ordering|0|dataclass writes common methods.|Dataclasses
Which method defines equality?|__eq__;__cmp__;__equals__;__same__|0|__eq__ powers ==.|Dunder methods
""",
    ),
    C(
        "Iterators and Generators", "a",
        "Understand the iterator protocol; Write generator functions with yield; Stream data without loading it all",
        "An iterable produces an iterator, and an iterator returns one item at a time from __next__ until it raises StopIteration. A generator function uses yield to produce values lazily, which keeps memory low when processing large files or streams.",
        'def xp_events(count):\n    for n in range(1, count + 1):\n        yield n * 10\n\nfor xp in xp_events(3):\n    print(xp, end=" ")\nprint()\nprint(sum(xp_events(3)))',
        "10 20 30\n60",
        syntax='def gen(n):\n    for i in range(n):\n        yield i\n\nit = iter(gen(3))\nnext(it)',
        real="A log analyser yields one parsed line at a time, so a 4 GB file never has to fit in memory.",
        mistakes="Reusing an exhausted generator and getting nothing; Calling a generator function without iterating it",
        notes="Generators are single-use: create a new one for a second pass.",
        terms="Generator: a function that yields values lazily; StopIteration: the signal that an iterator is exhausted",
        tasks="""
basic|Count generator|Yield 1 to 5 from a generator and print each value.||1 2 3 4 5|generator, yield|Loop over the generator.
basic|Squares generator|Yield squares of 1 to 4 and print the total.||30|generator, sum|sum() consumes the generator.
intermediate|Read lines lazily|Yield each non-empty line from a list of lines and print them.||a\nb|generator|Skip blank lines.
intermediate|Manual next()|Create an iterator and print three values using next().||1\n2\n3|iter, next|next(it) three times.
advanced|Infinite counter|Create an infinite generator and take the first five values with islice.||0 1 2 3 4|itertools.islice|itertools.islice(counter(), 5).
""",
        quiz="""
What does yield do?|Produces a value and pauses the function;Returns and exits;Raises StopIteration;Creates a list|0|Execution resumes on the next request.|Generators
What ends iteration?|StopIteration;break inside the generator;return None;yield None|0|The protocol uses StopIteration.|Protocol
""",
    ),
    C(
        "Decorators", "a",
        "Treat functions as values; Wrap a function without changing its callers; Preserve metadata with functools.wraps",
        "A decorator is a function that takes a function and returns a replacement. It adds behaviour such as logging, timing or caching around the original. functools.wraps keeps the original name and docstring so debugging stays sane.",
        'from functools import wraps\n\ndef logged(func):\n    @wraps(func)\n    def wrapper(*args, **kwargs):\n        print(f"Calling {func.__name__}")\n        return func(*args, **kwargs)\n    return wrapper\n\n@logged\ndef add(a, b):\n    return a + b\n\nprint(add(2, 3))',
        "Calling add\n5",
        syntax='def decorator(func):\n    @wraps(func)\n    def wrapper(*args, **kwargs):\n        return func(*args, **kwargs)\n    return wrapper\n\n@decorator\ndef target(): ...',
        real="Django uses decorators for login_required, permission checks and caching entire views.",
        mistakes="Forgetting functools.wraps and losing the decorated function's name; Forgetting to return the wrapper",
        notes="Decorators with arguments need one extra layer that returns the real decorator.",
        terms="Decorator: a callable that wraps another callable; Closure: a nested function that remembers outer variables",
        tasks="""
basic|Log calls|Write a decorator that prints Before and After around a function call.||Before\nrun\nAfter|decorator|Wrap and call the function.
basic|Double result|Write a decorator that doubles the return value of a function.||20|decorator|Multiply the result by 2.
intermediate|Repeat twice|Write a decorator that runs the function twice.||2 calls|decorator, loops|Loop inside the wrapper.
intermediate|Timing|Write a decorator that prints elapsed time using time.perf_counter().||elapsed: 0.0s|decorator, time|Measure before and after.
advanced|Decorator with argument|Write repeat(times=3) returning a decorator that runs the function three times.||3 calls|decorator factory|Return the real decorator.
""",
        quiz="""
What is a decorator?|A function that wraps another function;A class attribute;A type hint;A module|0|It returns a replacement callable.|Decorators
Why use functools.wraps?|To preserve the wrapped function's metadata;To speed up calls;To cache results;To allow recursion|0|It copies name and docstring.|Metadata
""",
    ),
    C(
        "Regular Expressions", "a",
        "Match patterns with the re module; Use groups and findall; Replace text with re.sub",
        "Regular expressions describe text patterns. re.search finds the first match, re.findall returns every match, and re.sub replaces matches. Raw strings (r\"...\") avoid double escaping, and groups capture parts of a match.",
        'import re\n\ntext = "Ada scored 95 in Python, Grace scored 88."\nscores = re.findall(r"\\d+", text)\nprint(scores)\nprint(re.sub(r"\\d+", "XX", text))',
        "['95', '88']\nAda scored XX in Python, Grace scored XX.",
        syntax='re.search(r"pattern", text)\nre.findall(r"\\d+", text)\nre.sub(r"\\d+", "X", text)\nm = re.match(r"(\\w+)@(\\w+)\\.com", email)',
        real="Form validation checks an email or phone number against a pattern before saving it.",
        mistakes="Forgetting the r prefix and getting escape warnings; Writing greedy patterns that swallow too much",
        notes="Use re.fullmatch when the entire string must match the pattern.",
        terms="Pattern: the regular expression describing allowed text; Group: a captured part of a match",
        tasks="""
basic|Find digits|Print every number found in a sentence.||[95, 88]|re.findall|Use the pattern r"\\d+".
basic|Extract words|Print all words of three or more letters.||['Python', 'rocks']|re.findall|Pattern r"[A-Za-z]{3,}".
intermediate|Validate email|Print valid or invalid for an email using fullmatch.||valid|re.fullmatch|Allow letters, digits, dot and @.
intermediate|Replace spaces|Replace runs of spaces with a single underscore.||hello_world|re.sub|Pattern r"\\s+".
advanced|Named groups|Parse a date like 2026-01-15 into year, month and day using named groups.||year=2026 month=01 day=15|groups|(?P<year>...).
""",
        quiz="""
Which returns all matches?|re.findall;re.search;re.match;re.split|0|findall returns a list of matches.|Matching
Why prefix patterns with r?|To avoid extra escaping in strings;To enable unicode;To make them faster;To allow comments|0|Raw strings keep backslashes literal.|Patterns
""",
    ),
    C(
        "Advanced Data Structures", "a",
        "Use Counter, defaultdict and deque; Apply heapq for priority queues; Choose the right tool for the job",
        "The collections and heapq modules provide structures tuned for common needs: Counter counts, defaultdict supplies defaults, deque is fast at both ends and heapq keeps the smallest item on top. Using them replaces hand-written bookkeeping.",
        'from collections import Counter, defaultdict, deque\n\nwords = ["python", "sql", "python", "go"]\nprint(Counter(words).most_common(1))\nindex = defaultdict(list)\nindex["python"].append(1)\nprint(dict(index))\nprint(deque([1, 2], maxlen=2))',
        "[('python', 2)]\n{'python': [1]}\ndeque([1, 2], maxlen=2)",
        syntax='Counter(items).most_common(3)\ndefaultdict(list)["key"].append(x)\nheapq.heappush(heap, value)\nheapq.heappop(heap)',
        real="A leaderboard keeps the top scores with heapq instead of sorting the full table on every request.",
        mistakes="Using a normal dict where defaultdict removes all the guard clauses; Mutating a heap by appending without heappush",
        notes="A heap is not fully sorted; only the smallest element is guaranteed at index 0.",
        terms="Priority queue: a structure that always returns the highest-priority item; Defaultdict: a dictionary that creates missing values automatically",
        tasks="""
basic|Count words|Count occurrences of each word in a sentence and print the most common.||('the', 2)|Counter|most_common(1).
basic|Group by length|Group words by their length using defaultdict.||{3: ['cat'], 4: ['dogs']}|defaultdict|Append to index[len(word)].
intermediate|Recent items|Keep only the last three items of a stream using deque with maxlen.||[3, 4, 5]|deque|maxlen=3.
intermediate|Top three|Print the three smallest numbers of a list using heapq.nsmallest.||[1, 2, 3]|heapq|nsmallest(3, numbers).
advanced|Task queue|Push three (priority, task) pairs into a heap and pop them in priority order.||low, mid, high|heapq|Tuples compare by first item.
""",
        quiz="""
Which counts occurrences?|Counter;deque;heapq;defaultdict|0|Counter counts hashable items.|collections
Which structure always returns the smallest item?|A min-heap;A deque;A set;A defaultdict|0|heapq implements a min-heap.|Heaps
""",
    ),
    C(
        "Database Connectivity", "a",
        "Connect to SQLite with sqlite3; Run parameterised queries; Commit changes and close connections",
        "Python ships with sqlite3, a file-based SQL database. A connection opens the database, a cursor runs SQL, and commit saves changes. Always pass values as parameters rather than gluing strings together, which prevents SQL injection.",
        'import sqlite3\n\nconnection = sqlite3.connect("progress.db")\ncursor = connection.cursor()\ncursor.execute("CREATE TABLE IF NOT EXISTS xp (user TEXT, points INTEGER)")\ncursor.execute("INSERT INTO xp VALUES (?, ?)", ("ada", 750))\nconnection.commit()\nfor row in cursor.execute("SELECT user, points FROM xp"):\n    print(row)\nconnection.close()',
        "('ada', 750)",
        syntax='conn = sqlite3.connect("app.db")\ncur = conn.cursor()\ncur.execute("SELECT * FROM t WHERE id = ?", (id,))\nconn.commit()\nconn.close()',
        real="A small internal tool stores inventory counts in SQLite without running a separate database server.",
        mistakes="Building SQL with f-strings and allowing injection; Forgetting commit, so writes disappear",
        notes="Use a with conn: block so changes commit or roll back together.",
        terms="Cursor: the object that sends SQL and reads rows; Parameterised query: SQL with placeholders and separate values",
        tasks="""
basic|Create a table|Create a students table with name and xp columns and print done.||done|sqlite3|Use CREATE TABLE IF NOT EXISTS.
basic|Insert a row|Insert one student and print the row count afterwards.||1|sqlite3, commit|Call commit before selecting.
intermediate|Read all rows|Insert two rows and print every row from the table.||('Ada', 750)|sqlite3, loops|Iterate over the cursor.
intermediate|Safe lookup|Select a row by name using a parameter instead of string formatting.||('Ada', 750)|parameters|Use ? placeholders.
advanced|Update and report|Increase a student's XP by 50, then print the updated row.||('Ada', 800)|sqlite3, UPDATE|Use UPDATE ... WHERE with parameters.
""",
        quiz="""
Why use ? placeholders?|To prevent SQL injection;To make SQL shorter;To run faster queries only;To avoid imports|0|Values never become SQL code.|Security
What saves changes in sqlite3?|connection.commit();cursor.close();connection.close();cursor.fetchall()|0|commit writes the transaction.|Transactions
""",
    ),
    C(
        "Multithreading Concepts", "a",
        "Start threads with threading; Understand the GIL; Use ThreadPoolExecutor for I/O work",
        "Threads let a program work on several tasks concurrently. CPython's GIL means only one thread runs Python bytecode at a time, so threads help with waiting (network, files) rather than pure CPU work. For CPU-heavy jobs use multiprocessing instead.",
        'from concurrent.futures import ThreadPoolExecutor\n\ndef fetch(url):\n    return f"downloaded {url}"\n\nwith ThreadPoolExecutor(max_workers=2) as pool:\n    results = list(pool.map(fetch, ["a.com", "b.com"]))\n\nprint(results)',
        "['downloaded a.com', 'downloaded b.com']",
        syntax='from concurrent.futures import ThreadPoolExecutor\n\nwith ThreadPoolExecutor(max_workers=4) as pool:\n    results = list(pool.map(work, items))',
        real="A scraper downloads twenty pages concurrently because most of the time is spent waiting for the network.",
        mistakes="Using threads for heavy calculations and expecting a speed-up; Sharing mutable state without a lock",
        notes="Use threading.Lock around shared counters, or avoid shared state entirely.",
        terms="GIL: the global interpreter lock that serialises bytecode execution; Race condition: a bug caused by unpredictable thread timing",
        tasks="""
basic|Run two threads|Start two threads that print their name, then join both.||Thread-1\nThread-2|threading|Pass target and .start().
basic|Thread pool map|Use ThreadPoolExecutor to square a list of five numbers.||[1, 4, 9, 16, 25]|concurrent.futures|pool.map(square, numbers).
intermediate|Locked counter|Increment a shared counter from two threads using a Lock.||2000|threading.Lock|Acquire around the update.
intermediate|Timeout wait|Start a thread, join it with a one second timeout and print still alive if it is slow.||still alive|join(timeout)|Check is_alive().
advanced|Ordered results|Run three jobs concurrently but print results in submission order.||RESULTS 1 2 3|executor.submit|Store futures then call result() in order.
""",
        quiz="""
What does the GIL limit?|Parallel execution of Python bytecode;Thread creation;Network access;File reads|0|Only one thread runs bytecode at a time.|GIL
Best use of threads?|I/O-bound waiting work;Pure CPU calculations;Replacing processes;Encrypting large files|0|Waiting releases the GIL.|Concurrency
""",
    ),
    C(
        "Memory Management Concepts", "a",
        "Explain reference counting and garbage collection; Predict aliasing bugs; Copy objects deliberately",
        "CPython frees an object when its reference count reaches zero and runs a cyclic garbage collector for reference loops. Understanding references explains why two names can point at the same list and why mutating through one changes the other. Copy explicitly when you need independence.",
        'import sys\n\nnumbers = [1, 2, 3]\nalias = numbers\nalias.append(4)\nprint(numbers, alias is numbers)\nprint(sys.getrefcount(numbers) > 1)',
        "[1, 2, 3, 4] True\nTrue",
        syntax='import copy\nnew = copy.copy(obj)       # shallow\nnew = copy.deepcopy(obj)   # recursive',
        real="A dashboard bug where every user shared one settings dict is an aliasing bug, fixed with a copy.",
        mistakes="Assuming assignment copies a list; Using a mutable default argument that is shared across calls",
        notes="Immutable objects such as strings and tuples are safe to share.",
        terms="Reference count: how many names point at an object; Shallow copy: a new container holding the same inner objects",
        tasks="""
basic|Prove aliasing|Create a list, alias it, change the alias and print both to show they are the same object.||[1, 2] [1, 2]|references|Use is to confirm identity.
basic|Real copy|Copy a list with list() and show the original is unchanged after modifying the copy.||[1] [1, 2]|copy|Use list.copy() or list().
intermediate|Shallow copy trap|Shallow-copy a nested list, modify an inner list and print both to show the shared inner object.||both changed|copy.copy|Inner lists are shared.
intermediate|Deep copy|Deep-copy the nested list so the original stays unchanged.||original unchanged|copy.deepcopy|Import copy.
advanced|Reference report|Print the reference count of a list before and after creating an alias.||counts increase|sys.getrefcount|Counts include temporary references.
""",
        quiz="""
What does assignment do to a list?|Binds another name to the same object;Copies the list;Clones deeply;Freezes the list|0|Names point at objects.|References
Which copy is fully independent?|deepcopy;copy;list();slicing|0|deepcopy recurses into nested objects.|Copying
""",
    ),
    C(
        "Testing and Debugging", "a",
        "Write assertions and unit tests; Debug with print and breakpoints; Use logging instead of stray prints",
        "Tests protect behaviour as code changes. assert checks a condition quickly, while unittest or pytest structures repeatable tests with clear failures. For debugging, narrow the problem with prints, then use breakpoint() to inspect live state, and switch to logging for anything long-lived.",
        'def add(a, b):\n    return a + b\n\nassert add(2, 3) == 5\nassert add(-1, 1) == 0\nprint("2 tests passed")',
        "2 tests passed",
        syntax='assert condition, "message"\n\nimport unittest\nclass TestX(unittest.TestCase):\n    def test_case(self):\n        self.assertEqual(2 + 2, 4)',
        real="Every quiz grading rule is checked by a test so a refactor cannot silently change the pass mark.",
        mistakes="Testing only the happy path; Leaving print debugging in production code",
        notes="Run tests with python -m unittest or python -m pytest; both exit non-zero on failure.",
        terms="Assertion: a statement that must be true; Regression: a bug that returns after it was fixed",
        tasks="""
basic|Assert a sum|Write add(a, b) and assert that add(2, 3) equals 5.||passed|assert|No output means success.
basic|Edge case|Assert that add(-1, 1) equals 0 as well.||passed|assert|Test negatives.
intermediate|Test a validator|Write is_valid_score(n) and assert True for 60 and False for 101.||passed|assert, conditionals|Test both boundaries.
intermediate|Test exception|Assert that dividing by zero raises ZeroDivisionError using assertRaises in unittest.||passed|unittest|Wrap in a TestCase.
advanced|Test suite|Write three unittest tests for a reverse() function, including an empty string.||Ran 3 tests|unittest|Subclass unittest.TestCase.
""",
        quiz="""
What does a failing assert do?|Raises AssertionError;Prints False;Returns None;Skips the test|0|Asserts raise on failure.|Assertions
Which tool inspects live state at a breakpoint?|breakpoint();print only;input();sys.exit()|0|breakpoint opens pdb.|Debugging
""",
    ),
    C(
        "Advanced Projects", "a",
        "Plan a multi-module Python project; Separate data, logic and interface; Package and document your work",
        "A real project separates concerns: data access, business rules and the user interface live in different modules. A clear folder layout, tests and a README make the project maintainable. This chapter frames the capstone that combines everything from the course.",
        'from pathlib import Path\n\nroot = Path(__file__).parent\ndata = root / "progress.json"\nprint(data.name)\nprint("Project ready:", root.exists())',
        "progress.json\nProject ready: True",
        syntax='project/\n  app.py\n  services/xp.py\n  services/courses.py\n  tests/test_xp.py\n  README.md',
        real="A study tracker with a CLI, JSON storage and tests is a portfolio project you can actually show.",
        mistakes="Putting every function in one file; Skipping tests until the project is too large to debug",
        notes="Start with the smallest working version, then add one feature at a time.",
        terms="Capstone: the final project that combines the course skills; Modular design: splitting a program into focused files",
        tasks="""
basic|Project skeleton|Create a folder layout for a small project and print the module names you plan to write.||app.py services tests|planning|Three lines are enough.
basic|Path handling|Print the name of a file path built with pathlib from the current directory.||progress.json|pathlib|Path("progress.json").name.
intermediate|Read config|Load a JSON config file and print one setting, with a fallback if it is missing.||theme: dark|json, pathlib|Wrap in try/except FileNotFoundError.
intermediate|CLI menu|Print a numbered menu and read a choice, repeating until the user types 0.||1. Add 2. List 0. Exit|input(), loops|Validate the choice.
advanced|Capstone plan|Write a one-page plan for a study tracker: features, data model, modules and three tests.||plan saved|planning, design|Keep each section to four bullets.
""",
        quiz="""
Why separate modules in a project?|To keep concerns isolated and testable;To make files longer;To avoid imports;To skip documentation|0|Focused modules are easier to test and change.|Architecture
What should a first release be?|The smallest working version;Every planned feature;A full rewrite later;Only a README|0|Ship small, then iterate.|Delivery
""",
    ),
]
