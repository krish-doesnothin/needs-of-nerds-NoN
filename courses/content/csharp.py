from courses.content.base import chapter as C, course

COURSE = course(
    "csharp", "C#", "core", "Intermediate", "C#", "#9B4F96", 24,
    "Modern, type-safe development on .NET.",
    "C# combines strong typing with modern conveniences such as properties, LINQ and async/await. "
    "It runs on .NET across Windows, Linux and macOS and powers desktop apps, web APIs and games "
    "built with Unity.",
    [
        C(
            "Introduction to C#", "b",
            "Write a console program; Understand the .NET toolchain; Print output with Console.WriteLine",
            "C# is a compiled, object-oriented language developed by Microsoft for the .NET platform. A console application starts in a top-level Program file where statements run from top to bottom. The .NET CLI builds and runs projects consistently across operating systems.",
            'using System;\n\nclass Program\n{\n    static void Main()\n    {\n        Console.WriteLine("Hello, nerd!");\n        Console.WriteLine("Running on .NET.");\n    }\n}',
            "Hello, nerd!\nRunning on .NET.",
            syntax='using System;\n\nclass Program\n{\n    static void Main()\n    {\n        Console.WriteLine("text");\n    }\n}',
            real="Unity games, enterprise web APIs and Windows desktop tools are commonly written in C#.",
            mistakes="Forgetting the semicolon; Naming the class differently from the file when using older project templates",
            notes="Create a project with dotnet new console and run it with dotnet run.",
            terms=".NET: the runtime and library platform for C#; Namespace: a container that groups related types",
            quiz="""
Which method prints a line in C#?|Console.WriteLine;print;System.out;echo|0|It writes text plus a newline.|Output
What does .NET provide?|A runtime and class library;A browser;A database;A CSS framework|0|C# runs on .NET.|Platform
""",
        ),
        C(
            "Variables and Strings", "b",
            "Declare typed and var variables; Build strings with interpolation; Read console input",
            "C# is statically typed but supports var for inferred types, which keeps declarations short without losing type safety. String interpolation with $ allows embedding expressions directly in text. Console.ReadLine returns text, so parse numbers with int.Parse or TryParse.",
            'using System;\n\nclass Program\n{\n    static void Main()\n    {\n        Console.Write("Name: ");\n        string name = Console.ReadLine();\n        int age = 25;\n        double height = 1.72;\n        Console.WriteLine($"{name} is {age} and {height}m tall.");\n    }\n}',
            "Ada is 25 and 1.72m tall.",
            syntax='int count = 10;\nvar price = 9.99;\nstring name = "Ada";\nConsole.WriteLine($"Name: {name}");\nint.Parse("42");',
            real="A signup form reads a name as text and parses an age, showing a validation message when parsing fails.",
            mistakes="Using == for strings in a case-sensitive comparison without knowing string.Equals options; Assuming ReadLine returns a number",
            notes="Prefer int.TryParse for user input because it returns false instead of throwing.",
            terms="Type inference: letting the compiler decide a type from the value; Interpolation: embedding expressions in a string with $",
            quiz="""
What does var do?|Infers the type at compile time;Makes a variable dynamic;Creates a constant;Skips type checking|0|The compiler determines the type.|Types
Which parses text without throwing?|int.TryParse;int.Parse;Convert.ToInt32;double.Parse|0|TryParse returns a boolean.|Parsing
""",
        ),
        C(
            "Control Flow and Methods", "b",
            "Write if/else and switch expressions; Loop with for and foreach; Define methods with parameters",
            "C# conditions require boolean expressions, and switch expressions return a value in one concise block. Arrays expose Length, and foreach walks every element. Methods declare parameter types and a return type, keeping programs modular.",
            'using System;\n\nclass Program\n{\n    static int Square(int n) => n * n;\n\n    static void Main()\n    {\n        int[] scores = { 72, 91, 65 };\n        int total = 0;\n        foreach (int score in scores) total += score;\n        string band = total > 200 ? "strong" : "steady";\n        Console.WriteLine($"{total} {band} {Square(4)}");\n    }\n}',
            "228 strong 16",
            syntax='if (x > 0) { } else { }\nstring band = score >= 60 ? "pass" : "retry";\nforeach (int item in items) { }\nstatic int Add(int a, int b) => a + b;',
            real="A checkout service uses a switch expression to map a payment method to a fee.",
            mistakes="Using = in a condition; Forgetting that integer division truncates",
            notes="Expression-bodied members with => keep one-line methods readable.",
            terms="Expression-bodied method: a method written with =>; foreach: a loop over every element of a collection",
            quiz="""
Which loop visits every element of an array?|foreach;for only;while;do|0|foreach iterates a collection.|Loops
What does a switch expression return?|A value;Nothing;A loop;An exception|0|It is an expression.|Switch
""",
        ),
        C(
            "Classes and Properties", "i",
            "Define classes with auto-properties; Use constructors and validation; Control access with private setters",
            "C# properties wrap fields with get and set accessors, and auto-properties remove the boilerplate entirely. A private setter or a validating setter protects invariants while still allowing reads. Constructors set up an object in a valid state.",
            'using System;\n\nclass Student\n{\n    public string Name { get; }\n    public int Xp { get; private set; }\n\n    public Student(string name, int xp)\n    {\n        Name = name;\n        Xp = xp;\n    }\n\n    public void AddXp(int amount) => Xp += amount;\n}\n\nclass Program\n{\n    static void Main()\n    {\n        var ada = new Student("Ada", 50);\n        ada.AddXp(25);\n        Console.WriteLine($"{ada.Name}: {ada.Xp} XP");\n    }\n}',
            "Ada: 75 XP",
            syntax='class Name\n{\n    public int Value { get; private set; }\n    public Name(int value) { Value = value; }\n}',
            real="An order class exposes a read-only total that only its own methods can change.",
            mistakes="Making every setter public and losing validation; Using a field where a property belongs",
            notes="Use init-only setters ({ get; init; }) for values fixed at creation.",
            terms="Property: a member that exposes a value through get and set; Invariant: a rule that must always hold",
            quiz="""
Which exposes a value with get and set?|A property;A method;A field only;An event|0|Properties control access to values.|Properties
What does private set allow?|Reading outside, writing only inside;No access at all;Writing anywhere;Only reading inside|0|It restricts mutation.|Encapsulation
""",
        ),
        C(
            "LINQ and Collections", "a",
            "Use List and Dictionary; Query collections with LINQ; Know when deferred execution matters",
            "The collections library provides List<T> and Dictionary<K,V>, and LINQ adds query operators such as Where, Select and OrderBy over any IEnumerable. LINQ queries are deferred: they run when enumerated, not when defined, which matters for performance and side effects.",
            'using System;\nusing System.Collections.Generic;\nusing System.Linq;\n\nclass Program\n{\n    static void Main()\n    {\n        var scores = new List<int> { 72, 91, 65, 88 };\n        var passing = scores.Where(s => s >= 70).OrderBy(s => s).ToList();\n        Console.WriteLine(string.Join(", ", passing));\n        Console.WriteLine(scores.Where(s => s >= 70).Average());\n    }\n}',
            "72, 88, 91\n83.667",
            syntax='using System.Linq;\nvar result = items.Where(x => x > 0).Select(x => x * 2).ToList();\nvar lookup = new Dictionary<string, int>();',
            real="An admin dashboard filters, sorts and averages database rows with LINQ instead of hand-written loops.",
            mistakes="Enumerating a deferred query repeatedly inside a loop; Modifying a collection while iterating over it",
            notes="Call ToList() when you need a stable snapshot or multiple enumerations.",
            terms="LINQ: language-integrated query operators over collections; Deferred execution: the query runs when enumerated",
            quiz="""
When does a LINQ query execute?|When it is enumerated;When it is declared;At compile time;Never|0|Execution is deferred.|LINQ
Which type stores key-value pairs?|Dictionary;List;Array;Queue|0|Dictionary maps keys to values.|Collections
""",
        ),
    ],
)
