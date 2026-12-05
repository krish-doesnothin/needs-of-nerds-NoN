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
        quiz="""
Which converts a dict to JSON text?|json.dumps;json.loads;json.parse;str(dict)|0|dumps means dump to string.|JSON
Which module provides date and timedelta?|datetime;time;calendar;json|0|They live in datetime.|Dates
""",
    ),
]
