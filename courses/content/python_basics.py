from courses.content.base import chapter as C

CHAPTERS = [
    C(
        "Introduction to Python", "b",
        "Explain what Python is and where it is used; Run a first program with print(); Recognise Python's readable, indented syntax",
        "Python is a general-purpose language created by Guido van Rossum and released in 1991. It is famous for readable syntax, a huge standard library and its use in web development, automation, data science and artificial intelligence. A Python program is a text file of instructions that the Python interpreter reads and executes line by line.",
        'print("Hello, nerd!")\nprint("Python is readable and powerful.")',
        "Hello, nerd!\nPython is readable and powerful.",
        syntax='print("text")',
        real="Instagram's backend, NASA tooling and thousands of automation scripts are written in Python.",
        mistakes="Forgetting the quotation marks around text; Using Print or PRINT because Python is case-sensitive",
        notes="Python 3 is the current version; Python 2 is retired.",
        terms="Interpreter: a program that reads and runs source code line by line; Statement: one instruction in a program",
        tasks="""
basic|Print a greeting|Write a program that prints exactly Hello, nerd!||Hello, nerd!|print(), strings|Put the text inside double quotes.; End the line with a closing parenthesis.
basic|Print three lines|Print your name, your city and your favourite language on three separate lines.||Ada\nLondon\nPython|print(), strings|Call print once per line.
intermediate|Label your output|Print two lines: Language: Python and Level: Beginner. Use one print per line.||Language: Python\nLevel: Beginner|strings, print()|Include the colon inside the string.
intermediate|Escape characters|Print a single line that contains a double quote: She said "hello".||She said "hello".|escaping, strings|Use the backslash before inner quotes.
advanced|Personal banner|Print a small three-line banner with a top border of equals signs, your name in the middle and a bottom border.||===========\nNEEDS OF NERDS\n===========|strings, print()|Repeat the border characters exactly.
""",
        quiz="""
Which function displays text in Python?|print();echo();console.log();display()|0|print() writes to standard output.|Output
Which of these is valid Python text?|"Hello";Hello;'Hello";<Hello>|0|Text must be wrapped in matching quotes.|Strings
""",
    ),
    C(
        "Installing and Understanding Python", "b",
        "Check the installed Python version; Run a .py file from a terminal; Use the interactive REPL for quick experiments",
        "Python is usually installed from python.org or a package manager. Once installed, the `python` command opens the interactive REPL, where each line runs immediately, while `python hello.py` runs a saved file. `pip` installs third-party packages into your environment.",
        '# hello.py\nprint("Running from hello.py")\nprint("Python version check:")\nprint(3 * 4)',
        "Running from hello.py\nPython version check:\n12",
        syntax='python --version\npython hello.py\npip install requests',
        real="Deployment scripts check `python --version` before installing dependencies so the server runs the expected interpreter.",
        mistakes="Typing python3 when only python exists (or the reverse); Running a file from the wrong folder",
        notes="Use a virtual environment (python -m venv .venv) per project to keep dependencies separate.",
        terms="REPL: read-evaluate-print loop that runs one line at a time; pip: Python's package installer",
        tasks="""
basic|Print a version banner|Print Python is ready on its own line.||Python is ready|print()|One print call is enough.
basic|Simple calculation file|Save a program that prints the result of 8 * 7.||56|arithmetic, print()|Print the expression directly.
intermediate|Two-line status|Print two lines: Environment: local and Dependencies: none.||Environment: local\nDependencies: none|strings, print()|Keep the labels exactly as written.
intermediate|Explain the REPL|Print a three-line explanation of what the REPL does, using your own words.||REPL runs one line at a time.|strings|No technical terms are required.
advanced|Startup checklist|Print a numbered checklist of four steps to run a Python file for the first time.||1. Open terminal\n2. Move to folder\n3. Run python file.py\n4. Read output|print(), planning|Use one print per step.
""",
        quiz="""
Which command runs a saved file named app.py?|python app.py;python;run app.py;pip app.py|0|Passing the file name to python executes it.|Running files
What does pip do?|Installs third-party packages;Runs the REPL;Compiles C code;Edits Python files|0|pip manages packages from the Python Package Index.|Tooling
""",
    ),
    C(
        "Variables and Data Types", "b",
        "Create variables with meaningful names; Use int, float, str, bool and None; Inspect types with type()",
        "A variable is a name that refers to a value stored in memory. Python is dynamically typed: you do not declare the type, the interpreter infers it from the value. The core built-in types are integers, floats, strings, booleans and the special value None.",
        'age = 25\nheight = 1.72\nname = "Ada"\nis_learning = True\nprint(type(age), type(height), type(name))\nprint(name, age, is_learning)',
        "<class 'int'> <class 'float'> <class 'str'>\nAda 25 True",
        syntax='name = value\nprint(type(value))',
        real="A game stores the player's score in an int, the health bar in a float and the player name in a str.",
        mistakes="Starting a variable name with a digit; Using a variable before assigning it",
        notes="Variable names are case-sensitive: Age and age are different variables.",
        terms="Variable: a name that refers to a value in memory; Dynamic typing: the type is decided by the value at runtime",
        tasks="""
basic|Store and print|Create variables for your name and age, then print them on one line.||Ada 25|variables, print()|Use two assignments before printing.
basic|Type inspection|Create one int, one float, one string and one boolean, then print type() of each.||<class 'int'> ...|type()|Call type inside print.
intermediate|Swap values|Store 5 in a and 9 in b, swap them, then print both.||a=9 b=5|variables|Python allows a, b = b, a.
intermediate|Temperature conversion|Store a Celsius value in a variable, convert to Fahrenheit and print both.||25C = 77.0F|arithmetic, floats|F = C * 9/5 + 32.
advanced|Profile card|Create variables for name, age, city and favourite language and print a four-line profile using f-strings.||Name: Ada\nAge: 25|f-strings, variables|Use {variable} inside an f-string.
""",
        quiz="""
What is the type of 3.0?|float;int;str;bool|0|A number with a decimal point is a float.|Types
Which name is invalid?|2nd_score;score_2;_score;score2|0|Names cannot start with a digit.|Naming
""",
    ),
    C(
        "Input and Output", "b",
        "Read text with input(); Convert input to numbers; Format output with f-strings",
        "The input() function reads a line from standard input and always returns a string. To do arithmetic you must convert it with int() or float(). print() writes to output and supports sep and end, while f-strings insert values directly inside text.",
        'name = input("Your name: ")\nage = int(input("Your age: "))\nprint(f"{name} is {age} years old.")\nprint("Next year:", age + 1)',
        "Your name: Ada\nYour age: 25\nAda is 25 years old.\nNext year: 26",
        syntax='value = input("Prompt: ")\nn = int(input("Number: "))\nprint(f"{n} squared is {n ** 2}")',
        real="Command-line tools ask for a username and password, then confirm: Logged in as ada.",
        mistakes="Doing maths on input without converting it; Forgetting the prompt text inside input()",
        notes="input() strips the newline but keeps spaces, so .strip() is useful for cleaning answers.",
        terms="Standard input: the text stream a program reads from; f-string: a string prefixed with f that inserts expressions in braces",
        tasks="""
basic|Echo input|Read a city name and print Hello, <city>!.|London|Hello, London!|input(), f-strings|Store the input in a variable.
basic|Number plus ten|Read a whole number and print the number plus ten.|7|17|int(), input()|Convert with int() first.
intermediate|Rectangle area|Read width and height, then print the area.|4\n5|20|int(), arithmetic|Multiply the two converted values.
intermediate|Temperature report|Read a Celsius temperature and print both Celsius and Fahrenheit values.|0|0C = 32.0F|float(), f-strings|Use float() for decimals.
advanced|Formatted invoice|Read an item name, quantity and unit price, then print three aligned lines with a total.|Pen\n3\n2.5|Item: Pen\nQty: 3\nTotal: 7.5|input(), arithmetic, formatting|Compute total before printing.
""",
        quiz="""
What type does input() return?|str;int;float;bool|0|input always returns text.|Input
Which f-string prints the value of n?|f"Value: {n}";"Value: {n}";f"Value: n";"Value:" {n}|0|The f prefix enables expression substitution.|Formatting
""",
    ),
    C(
        "Operators", "b",
        "Apply arithmetic operators including //, % and **; Compare values with comparison operators; Combine conditions with and, or and not",
        "Python provides arithmetic operators, comparison operators that produce booleans, and logical operators that combine conditions. The floor division // discards the fractional part, % gives the remainder, and ** raises to a power.",
        'a, b = 17, 5\nprint(a + b, a - b, a * b)\nprint(a / b, a // b, a % b, a ** 2)\nprint(a > b and b != 0)',
        "22 12 85\n3.4 3 2 289\nTrue",
        syntax='+  -  *  /  //  %  **\n==  !=  >  <  >=  <=\nand  or  not',
        real="A shop calculates change with %, checks stock with > and validates a login with and.",
        mistakes="Using = when you meant ==; Expecting 5 / 2 to produce 2 instead of 2.5",
        notes="Division / always returns a float in Python 3.",
        terms="Operand: a value an operator acts on; Modulo: the remainder after division",
        tasks="""
basic|All arithmetic|Print the sum, difference and product of 12 and 4.||16 8 48|arithmetic|One print can show all three.
basic|Remainder check|Read two numbers and print the remainder of the first divided by the second.|17\n5|2|%, input()|Handle the second number being non-zero.
intermediate|Even or odd|Read a number and print even or odd using %.|8|even|%, conditionals|Check number % 2 == 0.
intermediate|Average of three|Read three numbers and print their average with two decimals.|2\n3\n4|3.00|arithmetic, float()|Sum then divide by 3.
advanced|Compound interest|Read principal, rate and years, then print the final amount rounded to two decimals.|1000\n5\n2|1102.50|**, floats|amount = p * (1 + r/100) ** y.
""",
        quiz="""
What is 17 // 5?|3;3.4;2;4|0|Floor division drops the decimal part.|Floor division
What does 17 % 5 return?|2;3;3.4;0|0|17 = 3 * 5 + 2, so the remainder is 2.|Modulo
""",
    ),
    C(
        "Conditional Statements", "b",
        "Write if, elif and else branches; Understand indentation as block syntax; Use truthiness in conditions",
        "Conditions let a program choose between paths. Python uses indentation (four spaces is standard) to define which statements belong to a branch. Only the first matching branch runs, and else is optional.",
        'score = 72\nif score >= 90:\n    grade = "A"\nelif score >= 70:\n    grade = "B"\nelse:\n    grade = "C"\nprint("Grade:", grade)',
        "Grade: B",
        syntax='if condition:\n    statement\nelif other_condition:\n    statement\nelse:\n    statement',
        real="A login form checks whether the password is correct and shows a different message for locked accounts.",
        mistakes="Mixing tabs and spaces; Putting a colon after the condition but forgetting to indent the body",
        notes="Empty strings, 0, empty lists and None are falsy; most other values are truthy.",
        terms="Branch: one possible path through a conditional; Truthiness: whether a value counts as true in a condition",
        tasks="""
basic|Positive or negative|Read a number and print positive, negative or zero.|-4|negative|conditionals|Check zero before the sign tests.
basic|Voting age|Read an age and print eligible or not eligible for voting at 18.|20|eligible|comparison, if|Use >= 18.
intermediate|Grade bands|Read a score and print A (90+), B (70-89), C (50-69) or F (below 50).|72|B|elif|Order the branches from highest to lowest.
intermediate|Leap year|Read a year and print leap or common using the divisibility rules.|2024|leap|%, and/or|Divisible by 4 but not 100, unless also 400.
advanced|Login validation|Read a username and password. Print access granted only for admin with python123, otherwise access denied.|admin\npython123|access granted|and, nested if|Compare both values with ==.
""",
        quiz="""
Which keyword adds another condition after if?|elif;else if;elseif;then|0|elif is short for else if.|Branches
What does Python use to group a block?|Indentation;Braces;begin/end;Parentheses|0|Indentation defines blocks.|Indentation
""",
    ),
    C(
        "Loops", "b",
        "Repeat work with for and while; Control loops with break and continue; Generate sequences with range()",
        "A for loop visits each item of a sequence, such as the numbers produced by range(). A while loop repeats while its condition stays true, which makes it useful when the number of repetitions is unknown. break exits immediately and continue skips to the next iteration.",
        'for number in range(1, 6):\n    print(number, number ** 2)\ntotal = 0\nwhile total < 10:\n    total += 3\nprint("Total:", total)',
        "1 1\n2 4\n3 9\n4 16\n5 25\nTotal: 12",
        syntax='for item in sequence:\n    statement\n\nwhile condition:\n    statement',
        real="A countdown timer loops until the remaining time reaches zero; a menu loops until the user types quit.",
        mistakes="Forgetting to update the variable in a while loop, causing an infinite loop; Off-by-one errors with range()",
        notes="range(1, 6) produces 1, 2, 3, 4, 5 — the stop value is excluded.",
        terms="Iteration: one pass through a loop body; Infinite loop: a loop whose condition never becomes false",
        tasks="""
basic|Count to ten|Print the numbers 1 to 10, each on its own line.||1\n2\n...\n10|for, range|range(1, 11) stops at 11.
basic|Multiplication table|Read a number and print its table from 1 to 10.|3|3 x 1 = 3\n...|for, f-strings|Loop over range(1, 11).
intermediate|Sum of N numbers|Read N and print the sum 1 + 2 + ... + N.|5|15|loops, accumulation|Start total at 0 before the loop.
intermediate|Reverse a number|Read an integer and print its digits in reverse order.|1234|4321|while, %|Repeatedly take n % 10 and n // 10.
advanced|Nested pattern|Read a height and print a triangle of stars with one extra star per row.|4|*\n**\n***\n****|nested loops|Use an inner loop for stars and an outer loop for rows.
""",
        quiz="""
What does range(1, 4) produce?|1, 2, 3;1, 2, 3, 4;0, 1, 2, 3;1, 4|0|The stop value is excluded.|range
Which statement exits a loop immediately?|break;continue;stop;exit loop|0|break leaves the loop entirely.|Loop control
""",
    ),
    C(
        "Strings", "b",
        "Index and slice text; Use common string methods; Understand that strings are immutable",
        "A string is an ordered sequence of characters. Indexing reads one character, slicing copies a range, and methods such as upper(), strip() and replace() return new strings. Strings cannot be changed in place, so every transformation produces a new value.",
        'text = "Needs Of Nerds"\nprint(text.upper())\nprint(text[0:5])\nprint(text.replace("Nerds", "Nerds!"))\nprint(len(text.split()))',
        "NEEDS OF NERDS\nNeeds\nNeeds Of Nerds!\n3",
        syntax='s = "text"\ns[0]      s[-1]\ns[1:4]    s[::-1]\ns.strip() s.split() s.replace("a", "b")',
        real="A form trims spaces from an email address and lowercases it before saving it to the database.",
        mistakes="Trying to assign to a character position; Using index 5 for the fifth character (counting from one)",
        notes="Negative indexes count from the end: -1 is the last character.",
        terms="Immutable: cannot be changed after creation; Slice: a copy of part of a sequence",
        tasks="""
basic|Shout it|Read a sentence and print it in uppercase.|hello nerd|HELLO NERD|upper()|Call .upper() on the input.
basic|First and last|Read a word and print its first and last character separated by a space.|python|p n|indexing|Use word[0] and word[-1].
intermediate|Initials|Read a full name and print the initials in uppercase.|ada lovelace|A.L.|split(), indexing|Split on spaces and take the first character of each part.
intermediate|Word count|Read a sentence and print the number of words.|learn python today|3|split(), len()|split() without arguments handles repeated spaces.
advanced|Palindrome check|Read a word and print palindrome or not, ignoring case.|Level|palindrome|slicing, lower()|Compare word with word[::-1].
""",
        quiz="""
What is "python"[1:4]?|yth;ytho;pyt;tho|0|Slicing starts at index 1 and stops before 4.|Slicing
Which statement about strings is true?|They are immutable;They can be edited in place;They hold numbers only;They cannot be sliced|0|Methods return new strings.|Immutability
""",
    ),
    C(
        "Lists", "b",
        "Create and modify lists; Access items by index and slice; Use append, insert, remove and sort",
        "A list is an ordered, mutable collection written with square brackets. You can add, replace and remove items, and sort them in place. Lists keep duplicates and preserve insertion order.",
        'scores = [72, 91, 65]\nscores.append(88)\nscores.sort()\nprint(scores)\nprint(scores[0], scores[-1], len(scores))\nprint(scores[1:3])',
        "[65, 72, 88, 91]\n65 91 4\n[72, 88]",
        syntax='items = [1, 2, 3]\nitems.append(4)\nitems[0] = 10\nitems.sort()\nitems.pop()',
        real="A quiz platform keeps a list of scores, sorts them and reports the highest one.",
        mistakes="Using an index that is out of range; Assuming sort() returns a new list instead of sorting in place",
        notes="scores.sort() changes the list and returns None; sorted(scores) returns a new list.",
        terms="Mutable: can be changed after creation; Element: one item stored in a list",
        tasks="""
basic|Build a list|Create a list of three languages and print it.||['Python', 'SQL', 'Go']|lists|Use square brackets.
basic|Add and remove|Start with [1, 2, 3], append 4, remove 2 and print the result.||[1, 3, 4]|append(), remove()|Remove by value, not index.
intermediate|Largest value|Read five numbers into a list and print the largest.||1 9 3 4 2|9|lists, max()|Use max(list) after reading.
intermediate|Even numbers|Print only the even numbers from a list of integers.|1 2 3 4 5 6|2 4 6|loops, lists|Use number % 2 == 0.
advanced|Sort without sort|Sort a list of numbers manually using nested loops, then print it.|4 2 9 1|[1, 2, 4, 9]|lists, loops|Compare neighbours and swap.
""",
        quiz="""
Which method adds an item to the end of a list?|append();add();push();insert()|0|append adds one item at the end.|List methods
What is len([4, 8, 2])?|3;2;4;1|0|len counts elements.|Lists
""",
    ),
    C(
        "Tuples", "b",
        "Create tuples and access their items; Unpack tuples into variables; Know when to prefer a tuple over a list",
        "A tuple is an ordered collection that cannot be modified after creation. Tuples are written with parentheses, support indexing and unpacking, and are ideal for fixed groups of values such as coordinates or database rows.",
        'point = (3, 7)\nx, y = point\nprint(x, y)\nprint(point.count(3), point.index(7))',
        "3 7\n1 1",
        syntax='point = (3, 7)\nx, y = point\nsingle = (5,)',
        real="An API returns (status_code, body) as a tuple so callers can unpack both values at once.",
        mistakes="Writing a one-item tuple without the trailing comma; Trying to change a tuple item",
        notes="A one-item tuple needs a trailing comma: (5,) is a tuple, (5) is just the number 5.",
        terms="Tuple: an immutable ordered collection; Unpacking: assigning several items to several names at once",
        tasks="""
basic|Coordinate pair|Create a tuple for (4, 9) and print both values.||4 9|tuples, indexing|Index 0 and 1.
basic|Unpack three values|Create a tuple of three colours and unpack it into three variables, then print them.||red green blue|unpacking|a, b, c = tuple.
intermediate|Min and max|Read five numbers, then print a tuple containing the smallest and largest.|5 2 8 1 9|(1, 9)|tuples, min(), max()|Build the tuple from the results.
intermediate|Swap with tuples|Swap two variables using tuple unpacking and print them.||a=2 b=1|unpacking|a, b = b, a.
advanced|Named record|Store a student as (name, course, xp), unpack it and print a formatted line.||Name: Ada | Course: Python | XP: 750|unpacking, f-strings|Unpack first, then format.
""",
        quiz="""
Which creates a one-item tuple?|(5,);(5);[5];{5}|0|The trailing comma makes it a tuple.|Tuples
Why use a tuple instead of a list?|The data should not change;It is always faster to print;It allows duplicate values;It supports append|0|Immutability protects fixed data.|Immutability
""",
    ),
    C(
        "Sets", "b",
        "Create sets and remove duplicates; Use union, intersection and difference; Test membership quickly",
        "A set is an unordered collection of unique values. Adding a duplicate does nothing, which makes sets perfect for deduplication and fast membership checks. Set operations such as union and intersection express comparisons between groups clearly.",
        'skills = {"python", "sql", "python", "git"}\nprint(len(skills))\ncommon = {"python", "sql"} & skills\nprint(sorted(common))\nprint("rust" in skills)',
        "3\n['python', 'sql']\nFalse",
        syntax='s = {1, 2, 3}\ns.add(4)\ns.discard(2)\na | b   a & b   a - b',
        real="An analytics job deduplicates today's visitor IDs with a set before counting unique users.",
        mistakes="Expecting sets to keep insertion order; Adding a list to a set (lists are unhashable)",
        notes="Use set() for an empty set — {} creates an empty dictionary.",
        terms="Unique: appearing only once; Intersection: items present in both sets",
        tasks="""
basic|Remove duplicates|Read five words and print the unique ones in sorted order.|a b a c b|['a', 'b', 'c']|sets, sorted()|Convert the list to a set.
basic|Membership test|Create a set of three languages and print True if Python is present.||True|sets, in|Use "Python" in languages.
intermediate|Common values|Read two lists of numbers and print their common values as a sorted list.||1 2 3\n2 3 4|[2, 3]|sets, &|Intersect then sort.
intermediate|Difference|Print the values that appear in the first list but not the second.|1 2 3\n2|[1, 3]|sets, -|Use set difference.
advanced|Unique word report|Read a sentence and print the number of unique words and the sorted unique words.|the cat the dog|3\n['cat', 'dog', 'the']|sets, split()|Lowercase before splitting.
""",
        quiz="""
What does {1, 2} & {2, 3} produce?|{2};{1, 2, 3};{1, 3};set()|0|Intersection keeps shared items.|Set operations
Can a set contain duplicates?|No;Yes, up to two;Only strings;Only numbers|0|Membership is unique by definition.|Sets
""",
    ),
    C(
        "Dictionaries", "b",
        "Create key-value mappings; Read values safely with get(); Iterate over keys, values and items",
        "A dictionary stores values under unique keys. Lookups by key are fast and readable, which makes dictionaries the standard way to model records. Modern Python preserves insertion order when you loop over a dictionary.",
        'student = {"name": "Ada", "course": "Python", "xp": 750}\nprint(student["name"])\nprint(student.get("level", "Beginner"))\nstudent["xp"] += 50\nfor key, value in student.items():\n    print(key, "=", value)',
        "Ada\nBeginner\nname = Ada\ncourse = Python\nxp = 800",
        syntax='data = {"key": "value"}\ndata["key"]\ndata.get("missing", "default")\nfor k, v in data.items(): ...',
        real="A user profile is a dictionary: keys are field names and values are the stored details.",
        mistakes="Using a missing key with square brackets, which raises KeyError; Expecting dict order to be alphabetical",
        notes="Keys must be hashable: strings, numbers and tuples work; lists do not.",
        terms="Key: the unique identifier in a dictionary; Mapping: a collection that links keys to values",
        tasks="""
basic|Create a profile|Create a dictionary with name and language keys and print both values.||Ada Python|dictionaries|Use square brackets with the key.
basic|Safe lookup|Look up a missing key with a default value and print the default.||Beginner|get()|Pass the default as the second argument.
intermediate|Word frequency|Read a sentence and print each word with its count.|a b a|a: 2\nb: 1|dictionaries, loops|Use dict.get(word, 0) + 1.
intermediate|Update a value|Start with {"xp": 100}, add 50 and print the new value.||150|dict update|Use data["xp"] += 50.
advanced|Inventory total|Store item prices in a dictionary, read an item and quantity, then print the total cost.|pen\n3|7.5|dictionaries, arithmetic|Multiply the price by the quantity.
""",
        quiz="""
Which method reads a key without raising KeyError?|get();read();fetch();find()|0|get returns None or a default.|Lookups
What type are dictionary keys required to be?|Hashable;Lists;Dictionaries;Always strings|0|Lists cannot be keys.|Keys
""",
    ),
]
