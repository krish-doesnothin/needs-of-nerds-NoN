from courses.content.base import chapter as C, course

COURSE = course(
    "cpp", "C++", "core", "Intermediate", "C++", "#00599C", 28,
    "Power, performance and object-oriented control.",
    "C++ adds classes, references, templates and the standard template library to C's raw "
    "performance. It powers game engines, browsers, trading systems and embedded software. "
    "This course moves from iostream basics to STL containers and RAII memory management.",
    [
        C(
            "Introduction to C++", "b",
            "Compile a C++ program with g++; Use iostream and std::cout; Understand namespaces",
            "C++ is a compiled, statically typed language created by Bjarne Stroustrup as C with classes. Programs use the standard library for input and output through iostream. The std namespace holds library names, and `using namespace std;` is convenient in small programs.",
            '#include <iostream>\n\nint main() {\n    std::cout << "Hello, nerd!" << std::endl;\n    std::cout << "C++ is fast." << std::endl;\n    return 0;\n}',
            "Hello, nerd!\nC++ is fast.",
            syntax='#include <iostream>\nint main() { std::cout << "text" << std::endl; return 0; }',
            real="Unreal Engine, Chrome's rendering code and high-frequency trading systems use C++.",
            mistakes="Forgetting #include <iostream> before using std::cout; Missing the semicolon after a statement",
            notes="Compile with g++ hello.cpp -o hello, then run ./hello.",
            terms="Namespace: a named scope that groups identifiers; Stream: an object that moves data in or out",
            tasks="""
basic|Hello world|Print Hello, nerd! and exit with status 0.||Hello, nerd!|cout|Use std::cout or using namespace std.
basic|Three lines|Print your name, course and level on three lines.||Ada\nC++\nBeginner|cout, endl|One statement each.
intermediate|Arithmetic output|Print the sum and product of 6 and 7.||13 42|cout, arithmetic|Send both expressions to cout.
intermediate|Using a namespace|Add using namespace std and print a message without std:: prefixes.||ready|namespace|Put the using line after includes.
advanced|Formatted table|Print two rows with columns aligned using setw from iomanip.||Ada    95|iomanip, setw|#include <iomanip>.
""",
            quiz="""
Which header provides std::cout?|<iostream>;<stdio.h>;<string>;<vector>|0|iostream defines the standard streams.|Headers
What does std::endl do?|Ends the line and flushes;Only ends the line;Clears the screen;Prints a space|0|It writes a newline and flushes the stream.|Streams
""",
        ),
        C(
            "Variables and Input", "b",
            "Declare primitive types; Read input with std::cin; Use std::string and getline",
            "C++ has primitive types such as int, double, char and bool, plus std::string for text. std::cin reads whitespace-separated values, while getline reads a whole line including spaces. Types must be declared before use, and automatic conversion happens when you mix them.",
            '#include <iostream>\n#include <string>\n\nint main() {\n    std::string name;\n    int age;\n    std::cin >> name >> age;\n    std::cout << name << " is " << age << " years old." << std::endl;\n    return 0;\n}',
            "Ada is 25 years old.",
            syntax='int n = 5;\ndouble price = 9.99;\nstd::string name;\nstd::cin >> name;\nstd::getline(std::cin, line);',
            real="A console tool reads a filename and a count, then processes exactly that many records.",
            mistakes="Using cin >> for text with spaces instead of getline; Reading into an uninitialised variable after a failed extraction",
            notes="cin >> stops at whitespace; check cin.fail() after reading numbers.",
            terms="Extraction operator: >> reads formatted input; getline: reads text up to a newline",
            tasks="""
basic|Read and print|Read a name and print Hello, <name>!.||Ada|cin, string|Declare the string first.
basic|Sum two ints|Read two integers and print their sum.|4 5|9|cin|Use two extraction operators.
intermediate|Full name|Read a full name with spaces using getline and print it.||Ada Lovelace|getline|Consume the leftover newline first.
intermediate|Average|Read three doubles and print their average with two decimals.|2 3 4|3.00|cin, iomanip|Use fixed and setprecision.
advanced|Type sizes|Print sizeof(int), sizeof(double) and sizeof(std::string).||4 8 32|sizeof|Values may vary by platform.
""",
            quiz="""
Which reads a whole line including spaces?|std::getline;std::cin >>;std::cout;std::readline|0|getline stops only at the newline.|Input
Which type stores true or false?|bool;int only;char;string|0|bool holds boolean values.|Types
""",
        ),
        C(
            "Control Flow and Functions", "b",
            "Write if and switch statements; Use for and while loops; Pass arguments by reference",
            "C++ keeps C's control flow and adds references for efficient parameter passing. A reference parameter (int &x) lets a function modify the caller's variable without pointer syntax. Function overloading lets several functions share a name when their parameter types differ.",
            '#include <iostream>\n\nint square(int n) { return n * n; }\nvoid addTen(int &value) { value += 10; }\n\nint main() {\n    int total = 0;\n    for (int i = 1; i <= 4; i++) total += square(i);\n    addTen(total);\n    std::cout << total << std::endl;\n    return 0;\n}',
            "40",
            syntax='if (x > 0) { ... } else { ... }\nfor (int i = 0; i < n; i++) { ... }\nvoid f(int &value) { value++; }',
            real="A physics loop integrates motion frame by frame and updates velocities by reference.",
            mistakes="Using = in a condition; Forgetting that a reference parameter changes the caller's value",
            notes="Prefer references for large objects and const references when the function only reads.",
            terms="Reference: an alias for an existing object; Overloading: several functions with one name but different parameters",
            tasks="""
basic|Odd or even|Read an int and print even or odd.||8|even|%, if|Check n % 2 == 0.
basic|Sum to N|Read n and print 1 + ... + n.|5|15|for|Accumulate in a loop.
intermediate|Max function|Write int maxOf(int a, int b) and print the larger value.||9|functions|Return the bigger argument.
intermediate|Modify by reference|Write a function that increments its int reference parameter.||11|references|Use int &value.
advanced|Prime check|Read n and print prime or not using trial division.|13|prime|for, %|Check divisors up to sqrt(n).
""",
            quiz="""
What does int &x declare?|A reference to an int;A pointer to an int;A copy of an int;A constant int|0|The ampersand makes an alias.|References
Which loop always runs at least once?|do-while;for;while;range-for|0|The condition is checked after the body.|Loops
""",
        ),
        C(
            "Classes and Objects", "i",
            "Define classes with constructors; Encapsulate fields with private and public; Use const member functions",
            "A class bundles data and behaviour, and access specifiers control what the outside world can touch. Constructors initialise objects, and a member initialiser list is the idiomatic way to set fields. Marking a method const promises it will not modify the object.",
            '#include <iostream>\n#include <string>\n\nclass Student {\nprivate:\n    std::string name;\n    int xp;\npublic:\n    Student(std::string n, int x) : name(n), xp(x) {}\n    void addXp(int amount) { xp += amount; }\n    int getXp() const { return xp; }\n};\n\nint main() {\n    Student ada("Ada", 50);\n    ada.addXp(25);\n    std::cout << ada.getXp() << std::endl;\n    return 0;\n}',
            "75",
            syntax='class Name {\nprivate:\n    int value;\npublic:\n    Name(int v) : value(v) {}\n    int get() const { return value; }\n};',
            real="A GameEntity class hides health and exposes takeDamage(), so no other code can corrupt the value.",
            mistakes="Forgetting the semicolon after a class definition; Declaring a getter non-const so const objects cannot call it",
            notes="Prefer initialiser lists over assignment in the constructor body.",
            terms="Constructor: a special member that initialises an object; Encapsulation: hiding internal state behind a public interface",
            tasks="""
basic|Student class|Create a Student class with name and xp and print the xp.||50|class, constructor|Add a getter.
basic|Rectangle|Create a Rectangle class with width, height and area().||12|class, methods|Return width * height.
intermediate|Bank account|Create an Account class with deposit() and balance(), rejecting negative deposits.||150|encapsulation, if|Keep balance private.
intermediate|const getter|Add a const method that returns a value and call it on a const object.||75|const|Mark the method const.
advanced|Counter class|Create a class with a static counter that counts created instances.||3|static members|Increment in the constructor.
""",
            quiz="""
Which access specifier hides members?|private;public;protected;static|0|private members are only visible inside the class.|Encapsulation
What does a const member function promise?|It will not modify the object;It runs faster;It returns a constant;It is static|0|The promise lets const objects call it.|Const
""",
        ),
        C(
            "STL Containers and Iterators", "i",
            "Use vector, map and set; Iterate with range-for; Choose containers by operation cost",
            "The standard template library provides tested containers: vector for dynamic arrays, map for sorted key lookups, unordered_map for hashing and set for uniqueness. Range-based for loops make iteration readable, and algorithms such as sort and find work across containers.",
            '#include <iostream>\n#include <vector>\n#include <map>\n#include <algorithm>\n\nint main() {\n    std::vector<int> scores = {72, 91, 65};\n    std::sort(scores.begin(), scores.end());\n    for (int score : scores) std::cout << score << " ";\n    std::cout << std::endl;\n    std::map<std::string, int> xp = {{"Ada", 750}};\n    std::cout << xp["Ada"] << std::endl;\n    return 0;\n}',
            "65 72 91\n750",
            syntax='std::vector<int> v = {1, 2, 3};\nv.push_back(4);\nstd::map<std::string, int> m;\nm["key"] = 1;\nfor (const auto &item : v) { ... }',
            real="A leaderboard keeps scores in a vector and player records in a map keyed by username.",
            mistakes="Using operator[] on a map for a read, which inserts a default entry; Erasing from a vector while iterating by index",
            notes="vector is contiguous and cache friendly; map is ordered, unordered_map has faster lookups.",
            terms="Container: an object that stores a collection; Iterator: a position in a container",
            tasks="""
basic|Vector push and print|Create a vector of three numbers, push a fourth and print all with a range-for.||1 2 3 4|vector|Use push_back.
basic|Vector sum|Print the sum of a vector of five ints.||15|vector, loops|Accumulate.
intermediate|Sort descending|Read five numbers into a vector, sort descending and print them.||9 5 2 1 0|sort|Use greater<int>().
intermediate|Word count|Count word frequencies with a map and print the most frequent word.||a: 2|map|Increment m[word].
advanced|Unique sorted|Remove duplicates from a vector and print the sorted unique values.||1 2 3|set|Use std::set.
""",
            quiz="""
Which header provides std::vector?|<vector>;<array>;<list>;<map>|0|vector lives in its own header.|Containers
What does map guarantee about keys?|They are sorted;They are hashed;They are unique but unordered;They are mutable|0|std::map is ordered by key.|Maps
""",
        ),
        C(
            "Memory and RAII", "a",
            "Allocate with new and delete; Apply RAII and smart pointers; Avoid leaks and dangling references",
            "C++ gives you manual control of heap memory, but modern C++ prefers deterministic cleanup through RAII: resources are released by destructors. Smart pointers unique_ptr and shared_ptr encode ownership, which removes most manual delete calls and the leaks they cause.",
            '#include <iostream>\n#include <memory>\n\nclass Buffer {\npublic:\n    Buffer() { std::cout << "acquired" << std::endl; }\n    ~Buffer() { std::cout << "released" << std::endl; }\n};\n\nint main() {\n    auto buffer = std::make_unique<Buffer>();\n    std::cout << "working" << std::endl;\n    return 0;\n}',
            "acquired\nworking\nreleased",
            syntax='auto p = std::make_unique<Buffer>();\nauto shared = std::make_shared<Buffer>();\n// no delete needed',
            real="A file handle wrapped in a class closes itself in the destructor, even when an exception is thrown.",
            mistakes="Deleting the same pointer twice; Using a raw pointer after its unique_ptr went out of scope",
            notes="Prefer make_unique and make_shared over raw new; most code should never call delete.",
            terms="RAII: resource acquisition is initialisation, tying lifetime to objects; Smart pointer: an object that owns and releases a pointer",
            tasks="""
basic|Heap allocation|Allocate one int with new, assign 42, print it and delete it.||42|new, delete|Pair every new with delete.
basic|Unique pointer|Create a unique_ptr<int> holding 7 and print the value.||7|unique_ptr|Dereference like a pointer.
intermediate|Destructor message|Create a class that prints in its constructor and destructor, then instantiate it in a scope.||acquired\nreleased|destructor|Scope ends before return.
intermediate|Dynamic array|Allocate an array of five ints with new[], fill it, print the sum and delete[].||15|new[], delete[]|Use delete[] for arrays.
advanced|Ownership transfer|Pass a unique_ptr to a function using std::move and print the value there.||42|move, unique_ptr|Do not use the pointer after moving.
""",
            quiz="""
What does RAII rely on?|Destructors releasing resources;Garbage collection;Manual delete calls;Reference counting only|0|Lifetime ends with the object.|RAII
Which smart pointer allows several owners?|shared_ptr;unique_ptr;weak_ptr;raw pointer|0|shared_ptr counts owners.|Smart pointers
""",
        ),
    ],
)
