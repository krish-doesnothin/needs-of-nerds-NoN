from courses.content.base import chapter as C

CHAPTERS = [
    C(
        "Functions", "i",
        "Define reusable functions with def; Pass positional and default arguments; Return results instead of printing inside functions",
        "A function groups statements under a name so you can reuse them. Parameters are the names in the definition, arguments are the values you pass, and return sends a result back to the caller. Default arguments make a parameter optional, and docstrings document intent.",
        'def greet(name, language="Python"):\n    """Return a friendly greeting."""\n    return f"Hello {name}, welcome to {language}!"\n\nprint(greet("Ada"))\nprint(greet("Grace", "Go"))',
        "Hello Ada, welcome to Python!\nHello Grace, welcome to Go!",
        syntax='def function_name(parameter, optional="default"):\n    return result',
        real="Every web view, helper and data pipeline step you write in Django is a function.",
        mistakes="Printing inside a function when the caller needs the value; Forgetting that default arguments are evaluated once",
        notes="A function without an explicit return returns None.",
        terms="Parameter: a name listed in a function definition; Return value: the result a function sends back",
        tasks="""
basic|Greeting function|Write greet(name) that returns Hello, <name>! and print it for Ada.||Hello, Ada!|functions, return|Call it inside print().
basic|Square function|Write square(n) that returns n * n and print square(7).||49|functions|Return, do not print, inside the function.
intermediate|Default argument|Write power(base, exponent=2) and print power(5) and power(2, 3).||25\n8|default arguments|Give exponent a default value.
intermediate|Even filter|Write is_even(n) returning True or False, then print results for 4 and 7.||True\nFalse|functions, return|Return the comparison directly.
advanced|Mini calculator|Write calculate(a, b, operator) supporting +, -, *, / and return the result or an error message.||calculate(6, 3, "*") -> 18|functions, conditionals|Use if/elif on the operator.
""",
        quiz="""
What does a function return if it has no return statement?|None;0;An empty string;The last printed value|0|Python returns None implicitly.|Return values
Which defines a function in Python?|def name():;function name();def name;func name()|0|def introduces a function definition.|Functions
""",
    ),
    C(
        "Recursion", "i",
        "Identify a base case and a recursive case; Trace a recursive call stack; Avoid infinite recursion",
        "Recursion solves a problem by calling the same function with a smaller input. Every recursive function needs a base case that stops the calls and a recursive case that moves closer to it. Python limits recursion depth to protect the stack.",
        'def factorial(n):\n    if n <= 1:\n        return 1\n    return n * factorial(n - 1)\n\nprint(factorial(5))\nprint(factorial(1))',
        "120\n1",
        syntax='def f(n):\n    if base_condition:\n        return base_value\n    return combine(n, f(smaller_n))',
        real="File-system tools walk nested folders recursively because each folder can contain more folders.",
        mistakes="Forgetting the base case, causing RecursionError; Not reducing the argument on each call",
        notes="Recursion suits trees and divide-and-conquer; loops are simpler for plain counting.",
        terms="Base case: the condition that stops recursion; Call stack: the record of active function calls",
        tasks="""
basic|Countdown|Write a recursive function that prints numbers from n down to 1.|4|4 3 2 1|recursion, base case|Stop when n reaches 0.
basic|Sum to N|Return 1 + ... + n recursively.|5|15|recursion|sum(n) = n + sum(n - 1).
intermediate|Fibonacci|Return the nth Fibonacci number recursively, with fib(0) = 0.|7|13|recursion|Two base cases: 0 and 1.
intermediate|Power|Compute base ** exponent recursively without **.|2 5|32|recursion|Multiply base by power(base, exponent - 1).
advanced|Reverse a string|Reverse a string recursively.|python|nohtyp|recursion, strings|Move the first character after the reversed remainder.
""",
        quiz="""
What happens without a base case?|RecursionError from exceeding the depth limit;Python returns 0;The loop runs once;The function returns None|0|Calls never stop, so the stack overflows.|Recursion
In factorial(n), what is the recursive call?|factorial(n - 1);factorial(n);factorial(n + 1);factorial(1)|0|The argument must shrink.|Recursive case
""",
    ),
    C(
        "Modules and Packages", "i",
        "Import modules and specific names; Use the standard library; Structure a small package with __init__.py",
        "A module is a .py file you can import; a package is a folder of modules. Importing gives access to functions and constants without rewriting them. The standard library ships modules for maths, randomness, dates and files.",
        'import math\nfrom random import randint\nfrom datetime import date\n\nprint(math.sqrt(81))\nprint(math.pi > 3)\nprint(randint(1, 6) >= 1)\nprint(date(2026, 1, 1).year)',
        "9.0\nTrue\nTrue\n2026",
        syntax='import module\nfrom module import name\nimport module as alias',
        real="A Django project is a package of apps, each app a package of modules such as views and models.",
        mistakes="Naming your own file math.py and shadowing the standard library; Creating circular imports",
        notes="Install third-party packages with python -m pip inside a virtual environment.",
        terms="Module: a single importable .py file; Package: a directory of modules",
        tasks="""
basic|Use math|Import math and print the square root of 144 and pi rounded to two decimals.||12.0\n3.14|import, math|Use round(value, 2).
basic|Random die|Import randint and print a random number between 1 and 6.||5|random|randint(1, 6).
intermediate|Date report|Import date and print the year of the date 2026-01-01.||2026|datetime|date(2026, 1, 1).year.
intermediate|Your own module|Create tools.py with triple(n), import it and print triple(7).||21|modules|Import the file name without .py.
advanced|Alias and rounding|Import math as m and print m.floor(4.9) and m.ceil(4.1).||4\n5|import alias|Two calls.
""",
        quiz="""
Which imports only sqrt from math?|from math import sqrt;import sqrt from math;import math.sqrt;using math.sqrt|0|The from form imports a single name.|Imports
Why avoid naming a file random.py?|It shadows the standard library module;Python refuses to run it;It becomes a package;It runs twice|0|Local modules take precedence.|Naming
""",
    ),
    C(
        "File Handling", "i",
        "Open files safely with with; Read and write text files; Choose the right file mode",
        "Files let a program keep data between runs. open() takes a path and a mode: r reads, w overwrites, a appends and x creates new. The with statement closes the file automatically even when an error occurs.",
        'with open("notes.txt", "w", encoding="utf-8") as file:\n    file.write("chapter 16\\n")\n\nwith open("notes.txt", encoding="utf-8") as file:\n    print(file.read().strip())',
        "chapter 16",
        syntax='with open("data.txt", encoding="utf-8") as f:\n    text = f.read()',
        real="A CLI tool writes a log file after each run so the next run can report what happened.",
        mistakes="Using mode w when you meant a and losing content; Forgetting encoding on accented text",
        notes="Prefer with so files close even when an exception is raised.",
        terms="File mode: the flag that decides read, write or append behaviour; Context manager: an object used with that cleans up automatically",
        tasks="""
basic|Write a line|Write Needs Of Nerds to notes.txt and read it back.||Needs Of Nerds|open(), write()|Open for writing, then reading.
basic|Append a line|Append a second line to an existing file and print the contents.||line 1\nline 2|append mode|Use mode "a".
intermediate|Count lines|Read a file and print how many lines it contains.||3|loops, files|Iterate over the file object.
intermediate|Copy a file|Copy the contents of one file into a new file.||same text|files|Write each line as you read it.
advanced|Word report|Read a file and write each unique word with its count to a new file.||python: 2|dict, files|Count first, then write.
""",
        quiz="""
Which mode adds to the end of a file without erasing it?|"a";"w";"r";"x"|0|Append keeps existing content.|File modes
Why use a with block?|The file closes automatically;It runs faster;It encrypts the file;It creates the file|0|Cleanup happens even after errors.|Context managers
""",
    ),
    C(
        "Exception Handling", "i",
        "Catch specific exceptions with try/except; Run cleanup code with finally; Raise your own errors with raise",
        "An exception interrupts normal flow when something goes wrong, such as dividing by zero or reading a missing file. Handling exceptions lets a program recover gracefully. Catch the narrowest exception you can and never hide errors you do not understand.",
        'def divide(a, b):\n    try:\n        return a / b\n    except ZeroDivisionError:\n        return "Cannot divide by zero"\n    finally:\n        print("Attempt finished")\n\nprint(divide(10, 2))\nprint(divide(1, 0))',
        "Attempt finished\n5.0\nAttempt finished\nCannot divide by zero",
        syntax='try:\n    risky()\nexcept ValueError as error:\n    print(error)\nfinally:\n    cleanup()',
        real="A login view catches a missing record and shows a friendly message instead of a 500 error.",
        mistakes="Using a bare except that swallows every bug; Wrapping the whole program in one try block",
        notes="Raise ValueError for invalid data and catch only what you can handle.",
        terms="Exception: an error object raised at runtime; Propagation: passing an unhandled exception up the call stack",
        tasks="""
basic|Safe division|Read two numbers and print the result or Cannot divide by zero.|10\n0|Cannot divide by zero|try/except|Catch ZeroDivisionError.
basic|Integer validation|Read a value and print Invalid number if it is not an integer.|abc|Invalid number|ValueError|Convert inside try.
intermediate|First item|Return the first item of a list, handling empty lists.||[] -> Empty list|IndexError|Return a fallback value.
intermediate|Custom error|Raise ValueError when a score is outside 0-100 and print the message.|120|Score must be 0-100|raise|Validate before returning.
advanced|Retry loop|Read numbers until a valid integer is provided, then print its square.|abc\n7|49|loop, try/except|Wrap conversion in try inside a while loop.
""",
        quiz="""
Which block always runs?|finally;except;else;raise|0|finally runs whether or not an error occurred.|Cleanup
Which exception does 1 / 0 raise?|ZeroDivisionError;ValueError;TypeError;KeyError|0|Division by zero has its own error type.|Exceptions
""",
    ),
    C(
        "Object-Oriented Programming", "i",
        "Model real concepts with classes; Initialise objects in __init__; Use self to store attributes",
        "A class is a blueprint that bundles data (attributes) and behaviour (methods). Creating an instance runs __init__, which sets up the object's initial state. Methods receive self, the specific object they act on.",
        'class Student:\n    def __init__(self, name, xp=0):\n        self.name = name\n        self.xp = xp\n\n    def add_xp(self, amount):\n        self.xp += amount\n\nada = Student("Ada")\nada.add_xp(50)\nprint(ada.name, ada.xp)',
        "Ada 50",
        syntax='class ClassName:\n    def __init__(self, value):\n        self.value = value\n\n    def method(self):\n        return self.value',
        real="Every Django model is a class with fields and methods such as level().",
        mistakes="Forgetting self in the method signature; Reassigning self instead of an attribute",
        notes="Class names use CapWords, instances snake_case.",
        terms="Class: a blueprint for objects; Instance: one object created from a class",
        tasks="""
basic|Rectangle class|Create Rectangle with width, height and an area() method.||area: 12|class, methods|Pass width and height to __init__.
basic|Bank account|Create Account with a balance and a deposit(amount) method.||150|classes|Add the amount to self.balance.
intermediate|Student XP|Create Student with add_xp and level() returning Beginner below 150 XP.||Beginner|classes, conditionals|Return a string from level().
intermediate|Inventory item|Create Item with name, price, quantity and a total() method.||total: 15.0|classes, arithmetic|Multiply price by quantity.
advanced|Library|Create Library storing books in a list, with add_book() and count().||2 books|classes, lists|Create the list inside __init__.
""",
        quiz="""
What does __init__ do?|Initialises a new instance;Deletes an instance;Copies a class;Runs once per program|0|It sets attributes when an object is created.|Constructors
What does self refer to?|The current instance;The class itself;The module;The parent class|0|self binds methods to their object.|Methods
""",
    ),
    C(
        "Classes and Objects", "i",
        "Distinguish instance and class attributes; Control display with __str__; Expose computed values with @property",
        "Instance attributes belong to one object, while class attributes are shared by every instance. Special methods such as __str__ change behaviour in print() and f-strings. A property looks like an attribute but runs a method, keeping formatting consistent.",
        'class Course:\n    platform = "Needs Of Nerds"\n\n    def __init__(self, title):\n        self.title = title\n\n    def __str__(self):\n        return f"{self.title} on {self.platform}"\n\nprint(Course("Python"))\nprint(Course.platform)',
        "Python on Needs Of Nerds\nNeeds Of Nerds",
        syntax='class X:\n    shared = "value"\n    def __str__(self):\n        return "text"\n    @property\n    def computed(self):\n        return self.shared.upper()',
        real="Prices are exposed as a read-only property so they are always formatted the same way.",
        mistakes="Editing a class attribute through an instance and expecting every instance to change; __str__ returning a non-string",
        notes="A mutable class attribute such as a list is shared by all instances.",
        terms="Class attribute: a value shared by all instances; Property: a method accessed like an attribute",
        tasks="""
basic|Shared platform|Create a class where every instance reports the platform Needs Of Nerds.||Needs Of Nerds|class attributes|Define it at class level.
basic|Readable object|Add __str__ so print(object) shows its name.||Pen|__str__|Return a string.
intermediate|Instance counter|Create a class with a per-instance counter; change one instance and show the other is unchanged.||a=1 b=0|instance attributes|Assign inside __init__.
intermediate|Read-only label|Add a property label returning the title in uppercase.||PYTHON|@property|Decorate a method.
advanced|Validated property|Add a score property with a setter that rejects values below zero.||ValueError|@property, raise|Raise ValueError in the setter.
""",
        quiz="""
Which is shared by every instance?|A class attribute;An instance attribute;A local variable;A method argument|0|Class attributes live on the class.|Attributes
What must __str__ return?|A string;A number;None;A list|0|Python requires a string.|__str__
""",
    ),
    C(
        "Inheritance", "i",
        "Extend a class with a subclass; Reuse parent behaviour through super(); Override methods deliberately",
        "Inheritance lets a specialised class reuse and extend a general one. The subclass gains the parent's attributes and methods, can override behaviour and can call the parent version with super(). Use it when the subclass really is a kind of the parent.",
        'class Lesson:\n    def __init__(self, title):\n        self.title = title\n\n    def describe(self):\n        return f"Lesson: {self.title}"\n\nclass Quiz(Lesson):\n    def describe(self):\n        return f"Quiz for {self.title}"\n\nprint(Quiz("Loops").describe())\nprint(isinstance(Quiz("Loops"), Lesson))',
        "Quiz for Loops\nTrue",
        syntax='class Child(Parent):\n    def __init__(self, value):\n        super().__init__(value)\n\n    def method(self):\n        return super().method()',
        real="Django class-based views inherit list and detail behaviour, then override one method.",
        mistakes="Forgetting super().__init__ and losing parent attributes; Building deep hierarchies where composition is clearer",
        notes="Prefer composition (“has a”) when inheritance (“is a”) is not natural.",
        terms="Subclass: a class that inherits from another; Override: replace an inherited method",
        tasks="""
basic|Animal family|Create Animal with speak() and Dog inheriting it.||Dog says woof|inheritance|Override speak in Dog.
basic|Teacher subclass|Create Person with name and Teacher(Person) adding subject.||Ada teaches Python|super()|Call super().__init__.
intermediate|Shape area|Create Shape with area() returning 0 and Square overriding it.||16|inheritance|Pass the side to __init__.
intermediate|Call parent method|Override describe() but include the parent text via super().||Lesson: Loops (quiz)|super()|Concatenate the parent result.
advanced|Tiered accounts|Create Account with a withdrawal limit and PremiumAccount allowing a higher one.||withdrawn 500|inheritance, conditionals|Override the limit.
""",
        quiz="""
What does super() give access to?|The parent class;The subclass;The instance dictionary;The module|0|super() resolves the parent implementation.|Inheritance
When should inheritance be used?|When the subclass is a kind of the parent;Whenever two classes share a method;To avoid writing methods;Only for built-in classes|0|The is-a relationship should hold.|Design
""",
    ),
    C(
        "Polymorphism", "i",
        "Treat different objects through one interface; Rely on duck typing; Use special methods for natural behaviour",
        "Polymorphism means the same call works with different types, each responding in its own way. Python uses duck typing: if an object has the method you call, it works. Special methods such as __len__ and __add__ let your objects behave like built-in types.",
        'class Python:\n    def build(self):\n        return "readable scripts"\n\nclass Rust:\n    def build(self):\n        return "fast binaries"\n\nfor language in (Python(), Rust()):\n    print(language.build())',
        "readable scripts\nfast binaries",
        syntax='for item in items:\n    item.behaviour()\n\nclass X:\n    def __len__(self):\n        return 3',
        real="A reporting function loops over payment providers and calls charge() on each.",
        mistakes="Checking isinstance for every type instead of sharing a method; Assuming duck typing removes documentation needs",
        notes="If it has the method, Python treats it as the right kind of object.",
        terms="Polymorphism: one interface with many implementations; Duck typing: behaviour decided by methods, not declared types",
        tasks="""
basic|Same method, two classes|Create two classes with name() and print both through one loop.||Python\nRust|polymorphism|Use the same method name.
basic|Length of custom object|Implement __len__ and print len(object).||4|__len__|Return an integer.
intermediate|Payment providers|Create Card and Wallet with charge(amount), then loop and print each result.||card: 20\nwallet: 20|polymorphism|Keep signatures compatible.
intermediate|Area report|Loop over Square and Circle and print area() for each.||16\n78.5|polymorphism|Each class computes its own area.
advanced|Addable vectors|Create Vector with __add__ so two vectors combine with +.||(3, 5)|__add__|Return a new Vector.
""",
        quiz="""
Duck typing is based on what?|The methods an object provides;Its declared type;Its module name;Its inheritance chain only|0|Behaviour matters, not the class name.|Duck typing
Which special method supports len(obj)?|__len__;__size__;__count__;__length__|0|Python looks up __len__.|Special methods
""",
    ),
    C(
        "Data Structures", "i",
        "Choose between list, dict and set; Implement a stack and a queue; Reason about lookup complexity",
        "Different structures trade speed, order and uniqueness. Lists keep order and allow duplicates, dictionaries give fast key lookups, sets give fast membership, and collections.deque gives fast operations at both ends.",
        'from collections import deque\n\nstack = []\nstack.append("a")\nstack.append("b")\nprint(stack.pop())\n\nqueue = deque(["a", "b"])\nprint(queue.popleft())',
        "b\na",
        syntax='stack = []          # push/pop at the end\nqueue = deque()     # popleft at the front\nlookup = {}         # key in dict is O(1)\nunique = set()      # fast membership',
        real="A job queue uses deque so the oldest task leaves first without shifting the list.",
        mistakes="Using a list as a queue and paying O(n) for pop(0); Assuming dictionaries are sorted by value",
        notes="Membership on a list is O(n); on a set or dict it is about O(1).",
        terms="Stack: last in, first out; Queue: first in, first out",
        tasks="""
basic|Stack push and pop|Push 1, 2, 3 onto a list, pop twice and print what remains.||[1]|lists, stack|pop() removes from the end.
basic|Queue with deque|Add three names to a deque, remove one from the front and print it.||Ada|deque|popleft() removes the first item.
intermediate|Balanced brackets|Read a string of brackets and print balanced or not using a stack.||([]{})|balanced|stack, strings|Push openers, match closers.
intermediate|Fast lookup|Build a set of 100 numbers and check whether 73 is present.||True|sets|Use in, not a loop.
advanced|Word index|Read a sentence and map each word to the list of its positions.||a: [0, 2]|dict, lists|Enumerate the words and append indexes.
""",
        quiz="""
Which structure gives fast membership tests?|set;list;tuple;string|0|Sets hash their items.|Complexity
Which structure is first in, first out?|Queue;Stack;Set;Tuple|0|A queue removes the oldest item first.|Queues
""",
    ),
    C(
        "List Comprehensions", "i",
        "Build lists with one expression; Filter with an if clause; Write dictionary and set comprehensions",
        "A comprehension builds a collection from an iterable in one readable expression: expression, then for, then an optional if filter. Comprehensions are concise, but deeply nested ones or side effects inside them hurt readability.",
        'numbers = [1, 2, 3, 4, 5, 6]\nsquares = [n * n for n in numbers if n % 2 == 0]\nprint(squares)\nlengths = {word: len(word) for word in ["python", "sql"]}\nprint(lengths)',
        "[4, 16, 36]\n{'python': 6, 'sql': 3}",
        syntax='[expr for item in iterable if condition]\n{key: value for item in iterable}\n{item for item in iterable}',
        real="A dashboard builds a list of finished chapters with one comprehension instead of a loop and append.",
        mistakes="Putting the if before the for; Using a comprehension purely for side effects",
        notes="Use a loop when the body needs several statements or error handling.",
        terms="Iterable: an object you can loop over; Filter: an if clause that keeps matching items",
        tasks="""
basic|Squares|Build a list of squares from 1 to 10 with a comprehension.||[1, 4, 9, ...]|list comprehension|n * n for n in range(1, 11).
basic|Uppercase words|Turn a list of words into uppercase with a comprehension.||['PYTHON', 'SQL']|comprehension, upper()|Apply .upper() in the expression.
intermediate|Filter evens|From 1 to 20 keep only even numbers.||[2, 4, ...]|if clause|if n % 2 == 0.
intermediate|Length map|Build a dictionary of words to their lengths.||{'go': 2, 'rust': 4}|dict comprehension|word: len(word).
advanced|Flatten matrix|Turn [[1, 2], [3, 4]] into [1, 2, 3, 4].||[1, 2, 3, 4]|nested comprehension|Two for clauses in order.
""",
        quiz="""
Where does the if filter go?|After the for clause;Before the expression;Inside the expression;At the start|0|The filter follows the iteration.|Comprehensions
Which builds a dictionary?|{k: v for ...};[k: v for ...];(k: v for ...);{k, v for ...}|0|Braces with key: value make a dict.|Dictionary comprehension
""",
    ),
    C(
        "Working with Libraries", "i",
        "Convert data with json; Work with dates and times; Pick the right standard-library tool",
        "The standard library covers everyday tasks: json for data exchange, datetime for dates, math for calculations and random for sampling. Third-party packages extend this through pip. Check a function's return type before relying on it.",
        'import json\nfrom datetime import date\n\npayload = {"course": "Python", "xp": 750}\ntext = json.dumps(payload)\nprint(text)\nprint(json.loads(text)["xp"])\nprint(date(2026, 1, 1).year)',
        '{"course": "Python", "xp": 750}\n750\n2026',
        syntax='import json\njson.dumps(data)   # object to text\njson.loads(text)   # text to object\nfrom datetime import date, timedelta',
        real="A Django API serialises a dict to JSON so a browser can read it.",
        mistakes="Confusing json.dumps with json.loads; Mixing naive and timezone-aware datetimes",
        notes="Only dict, list, str, int, float, bool and None serialise to JSON by default.",
        terms="Serialisation: converting an object into a transferable format; Naive datetime: a datetime without timezone information",
        tasks="""
basic|Dict to JSON|Convert {"name": "Ada", "xp": 750} to a JSON string and print it.||{"name": "Ada", "xp": 750}|json.dumps|Import json first.
basic|JSON to dict|Parse {"level": 3} and print the level value.||3|json.loads|Use the key in square brackets.
intermediate|Days between dates|Print the days between 2026-01-01 and 2026-02-01.||31|datetime, timedelta|Subtract dates to get a timedelta.
intermediate|Random pick|Choose a random item from a list of five languages and print it.||Rust|random.choice|Import choice.
advanced|Save and reload|Dump a dict to a file, load it back and print one value.||750|json, files|json.dump and json.load with a with block.
""",
        quiz="""
Which converts a dict to JSON text?|json.dumps;json.loads;json.parse;str(dict)|0|dumps means dump to string.|JSON
Which module provides date and timedelta?|datetime;time;calendar;json|0|They live in datetime.|Dates
""",
    ),
]
