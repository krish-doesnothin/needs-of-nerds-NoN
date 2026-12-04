from django.db import transaction
from django.utils.text import slugify
from .models import Category, LanguageTopic, ProgrammingLanguage, QuizQuestion, Resource


CATEGORIES_DATA = [
    {
        "name": "Programming Language Docs & Compilers",
        "slug": "programming-docs-compilers",
        "domain": "software",
        "description": "Official language references, structured tutorials, and zero-setup online compilers for C, C++, Python, Java, JS, and SQL.",
    },
    {
        "name": "Web, Backend & DevTools",
        "slug": "web-backend-devtools",
        "domain": "software",
        "description": "Web frameworks, Git workflows, API design, and deployment tools used in VIT EDI software builds.",
    },
    {
        "name": "Microcontrollers & IoT",
        "slug": "microcontrollers-iot",
        "domain": "electronics",
        "description": "Arduino, ESP32, Raspberry Pi, sensor interfacing, and MQTT/Wi-Fi telemetry.",
    },
    {
        "name": "Circuit Simulators & PCB",
        "slug": "circuit-simulators-pcb",
        "domain": "electronics",
        "description": "Browser circuit sandboxes, schematic capture, and PCB layout suites.",
    },
    {
        "name": "CAD & 3D Modeling",
        "slug": "cad-3d-modeling",
        "domain": "mechanical",
        "description": "Parametric 3D modeling, assemblies, tolerances, and 3D printing slicing tools.",
    },
    {
        "name": "FEA, CFD & Robotics",
        "slug": "fea-cfd-robotics",
        "domain": "mechanical",
        "description": "Structural simulation, kinematics, ROS 2, and rapid prototyping workflows.",
    },
    {
        "name": "Numerical Computing & Sim",
        "slug": "numerical-computing-sim",
        "domain": "math",
        "description": "MATLAB/Octave, Python scientific stack, symbolic solvers, and interactive graphing.",
    },
    {
        "name": "Engineering Math & Signals",
        "slug": "engineering-math-signals",
        "domain": "math",
        "description": "Linear algebra, calculus, probability, and intuitive visual explanations.",
    },
    {
        "name": "Academic Writing & Research",
        "slug": "academic-writing-research",
        "domain": "general",
        "description": "LaTeX report templates, IEEE/Springer search, citation managers, and EDI documentation.",
    },
    {
        "name": "Student Perks & Project Ops",
        "slug": "student-perks-project-ops",
        "domain": "general",
        "description": "Free student developer packs, diagramming tools, and VIT EDI team collaboration hubs.",
    },
]


RESOURCES_DATA = [
    # Software & Programming Languages (Zero DSA clutter)
    {
        "category": "programming-docs-compilers",
        "title": "LearnCpp.com — Modern C++ Guide",
        "description": "Step-by-step free C++ tutorial covering functions, references, pointers, classes, and modern C++ best practices.",
        "link": "https://www.learncpp.com/",
        "is_featured": True,
    },
    {
        "category": "programming-docs-compilers",
        "title": "cppreference.com — C & C++ Reference",
        "description": "Authoritative language reference for C and C++ standard library headers, syntax rules, and STL containers.",
        "link": "https://en.cppreference.com/",
        "is_featured": False,
    },
    {
        "category": "programming-docs-compilers",
        "title": "Python Official Documentation",
        "description": "Official Python 3 tutorial, standard library reference, and language grammar guide.",
        "link": "https://docs.python.org/3/",
        "is_featured": True,
    },
    {
        "category": "programming-docs-compilers",
        "title": "Compiler Explorer (Godbolt)",
        "description": "Test C, C++, Python, and Java snippets side-by-side in your browser with instant compiler diagnostics.",
        "link": "https://godbolt.org/",
        "is_featured": False,
    },
    {
        "category": "programming-docs-compilers",
        "title": "SQLBolt — Interactive SQL Lessons",
        "description": "Learn SELECT, WHERE, JOINs, and GROUP BY through bite-sized interactive SQL tables right in your browser.",
        "link": "https://sqlbolt.com/",
        "is_featured": True,
    },
    {
        "category": "programming-docs-compilers",
        "title": "DevDocs — Unified Language Docs",
        "description": "Fast offline-capable documentation reader combining C, C++, Python, JavaScript, SQL, and Django in one place.",
        "link": "https://devdocs.io/",
        "is_featured": False,
    },
    {
        "category": "web-backend-devtools",
        "title": "Django Official Documentation",
        "description": "Comprehensive reference for Django models, ORM queries, templates, migrations, and REST API backends.",
        "link": "https://docs.djangoproject.com/en/stable/",
        "is_featured": True,
    },
    {
        "category": "web-backend-devtools",
        "title": "MDN Web Docs",
        "description": "Authoritative reference for HTML5, modern CSS Grid/Flexbox, Web APIs, and JavaScript ES6+.",
        "link": "https://developer.mozilla.org/en-US/",
        "is_featured": False,
    },
    {
        "category": "web-backend-devtools",
        "title": "Learn Git Branching",
        "description": "Interactive visual sandbox to master git commits, branching, rebasing, and resolving merge conflicts.",
        "link": "https://learngitbranching.js.org/",
        "is_featured": False,
    },
    {
        "category": "web-backend-devtools",
        "title": "Oracle Java Tutorials",
        "description": "Official tutorials covering Java OOP, inheritance, interfaces, generics, and collections.",
        "link": "https://docs.oracle.com/javase/tutorial/",
        "is_featured": False,
    },
    # Electronics & IoT
    {
        "category": "microcontrollers-iot",
        "title": "Wokwi — Online ESP32 & Arduino Simulator",
        "description": "Simulate ESP32, Arduino Uno, Raspberry Pi Pico, Wi-Fi, sensors, OLEDs, and servo motors right in your browser.",
        "link": "https://wokwi.com/",
        "is_featured": True,
    },
    {
        "category": "microcontrollers-iot",
        "title": "Random Nerd Tutorials (ESP32 / ESP8266)",
        "description": "Practical EDI project guides for MQTT, WebSockets, sensor interfacing, deep sleep, and Wi-Fi dashboards.",
        "link": "https://randomnerdtutorials.com/",
        "is_featured": True,
    },
    {
        "category": "microcontrollers-iot",
        "title": "Arduino Official Docs & Pinouts",
        "description": "Hardware pinouts, standard library references, PWM/ADC specs, and serial communication tutorials.",
        "link": "https://docs.arduino.cc/",
        "is_featured": False,
    },
    {
        "category": "microcontrollers-iot",
        "title": "Last Minute Engineers",
        "description": "Detailed wiring diagrams and working code for Ultrasonic, DHT22, MPU6050, LoRa, RFID, and motor drivers.",
        "link": "https://lastminuteengineers.com/",
        "is_featured": False,
    },
    {
        "category": "circuit-simulators-pcb",
        "title": "Falstad Circuit Simulator",
        "description": "Real-time browser analog & digital circuit simulator showing live current flow, waveforms, and op-amp behavior.",
        "link": "https://www.falstad.com/circuit/",
        "is_featured": True,
    },
    {
        "category": "circuit-simulators-pcb",
        "title": "Tinkercad Circuits",
        "description": "Beginner-friendly breadboard simulator for testing Arduino wiring and C++ code before hardware assembly.",
        "link": "https://www.tinkercad.com/circuits",
        "is_featured": False,
    },
    {
        "category": "circuit-simulators-pcb",
        "title": "KiCad EDA",
        "description": "Industry-grade open-source schematic capture and multi-layer PCB layout software with 3D Gerber viewer.",
        "link": "https://www.kicad.org/",
        "is_featured": False,
    },
    {
        "category": "circuit-simulators-pcb",
        "title": "AllAboutCircuits — Textbook & Calculators",
        "description": "Interactive calculators for resistor dividers, RC filters, trace widths, and semiconductor fundamentals.",
        "link": "https://www.allaboutcircuits.com/tools/",
        "is_featured": False,
    },
    # Mechanical & CAD
    {
        "category": "cad-3d-modeling",
        "title": "Onshape Free Education CAD",
        "description": "Cloud-native parametric 3D CAD with real-time team collaboration — runs in any browser with zero installation.",
        "link": "https://www.onshape.com/en/education/",
        "is_featured": True,
    },
    {
        "category": "cad-3d-modeling",
        "title": "GrabCAD Community Library",
        "description": "Download millions of free STEP/STL CAD models for motors, bearings, sensors, brackets, and chassis parts.",
        "link": "https://grabcad.com/library",
        "is_featured": True,
    },
    {
        "category": "cad-3d-modeling",
        "title": "FreeCAD Documentation & Workbench",
        "description": "Open-source parametric 3D modeler for mechanical parts, SheetMetal, FEM analysis, and technical drawings.",
        "link": "https://www.freecad.org/",
        "is_featured": False,
    },
    {
        "category": "cad-3d-modeling",
        "title": "PrusaSlicer & 3D Printing Guide",
        "description": "Infill patterns, layer height tuning, supports, and tolerance tips for rapid EDI enclosure fabrication.",
        "link": "https://help.prusa3d.com/category/prusaslicer_204",
        "is_featured": False,
    },
    {
        "category": "fea-cfd-robotics",
        "title": "SimScale Cloud FEA & CFD",
        "description": "Browser-based structural stress, thermal, and fluid flow simulation platform with student/community tier.",
        "link": "https://www.simscale.com/",
        "is_featured": False,
    },
    {
        "category": "fea-cfd-robotics",
        "title": "ROS 2 Official Documentation",
        "description": "Robot Operating System 2 tutorials for kinematics, URDF modeling, Gazebo simulation, and sensor fusion.",
        "link": "https://docs.ros.org/en/humble/",
        "is_featured": False,
    },
    {
        "category": "fea-cfd-robotics",
        "title": "507 Mechanical Movements",
        "description": "Animated visual encyclopedia of gears, linkages, cams, ratchets, and mechanical transmission mechanisms.",
        "link": "http://507movements.com/",
        "is_featured": False,
    },
    # Math & Simulation
    {
        "category": "numerical-computing-sim",
        "title": "Desmos Graphing & 3D Calculator",
        "description": "Instant interactive plotting for multivariable surfaces, vectors, regression fits, and differential curves.",
        "link": "https://www.desmos.com/calculator",
        "is_featured": True,
    },
    {
        "category": "numerical-computing-sim",
        "title": "NumPy & SciPy Scientific Python",
        "description": "Official user guides for fast matrix math, FFT signal processing, ODE solvers, and optimization.",
        "link": "https://numpy.org/doc/stable/",
        "is_featured": False,
    },
    {
        "category": "numerical-computing-sim",
        "title": "WolframAlpha Computational Engine",
        "description": "Symbolic integration, Laplace transforms, eigenvalues, and step-by-step engineering math verification.",
        "link": "https://www.wolframalpha.com/",
        "is_featured": False,
    },
    {
        "category": "numerical-computing-sim",
        "title": "GNU Octave (Open MATLAB Alternative)",
        "description": "Free high-level matrix and control-systems language largely syntax-compatible with MATLAB scripts.",
        "link": "https://octave.org/",
        "is_featured": False,
    },
    {
        "category": "engineering-math-signals",
        "title": "3Blue1Brown — Essence of Linear Algebra & Calculus",
        "description": "Intuitive geometric visualizations for matrices, eigenvectors, Fourier series, and neural networks.",
        "link": "https://www.3blue1brown.com/",
        "is_featured": True,
    },
    {
        "category": "engineering-math-signals",
        "title": "Paul's Online Math Notes",
        "description": "Clear engineering cheat sheets and worked examples for Calculus I-III and Differential Equations.",
        "link": "https://tutorial.math.lamar.edu/",
        "is_featured": False,
    },
    {
        "category": "engineering-math-signals",
        "title": "Seeing Theory — Probability & Statistics",
        "description": "Interactive visual textbook covering distributions, Bayes theorem, central limit theorem, and regression.",
        "link": "https://seeing-theory.brown.edu/",
        "is_featured": False,
    },
    # General Engineering & VIT EDI
    {
        "category": "academic-writing-research",
        "title": "Overleaf — Collaborative LaTeX & IEEE Templates",
        "description": "Browser-based LaTeX editor with official IEEE conference paper templates for VIT Pune EDI reports.",
        "link": "https://www.overleaf.com/latex/templates/tagged/ieee",
        "is_featured": True,
    },
    {
        "category": "academic-writing-research",
        "title": "Semantic Scholar & Research Papers",
        "description": "Search peer-reviewed IEEE/ACM papers, citation graphs, and literature survey summaries for EDI reviews.",
        "link": "https://www.semanticscholar.org/",
        "is_featured": False,
    },
    {
        "category": "academic-writing-research",
        "title": "Zotero Citation Manager",
        "description": "One-click bibliography generator supporting IEEE, APA, and BibTeX exports directly into Overleaf or Word.",
        "link": "https://www.zotero.org/",
        "is_featured": False,
    },
    {
        "category": "student-perks-project-ops",
        "title": "GitHub Student Developer Pack",
        "description": "Unlock free Copilot, JetBrains IDEs, Namecheap domains, DigitalOcean credits, and Figma Education with your @vit.edu email.",
        "link": "https://education.github.com/pack",
        "is_featured": True,
    },
    {
        "category": "student-perks-project-ops",
        "title": "Excalidraw — Architecture & Block Diagrams",
        "description": "Hand-drawn style infinite whiteboard for system architecture, hardware block diagrams, and flowcharts.",
        "link": "https://excalidraw.com/",
        "is_featured": False,
    },
    {
        "category": "student-perks-project-ops",
        "title": "Mermaid Live Editor",
        "description": "Generate clean sequence diagrams, ERDs, Gantt timelines, and flowcharts directly from markdown text.",
        "link": "https://mermaid.live/",
        "is_featured": False,
    },
]


LANGUAGES_CURRICULUM = [
    {
        "name": "C++",
        "slug": "cpp",
        "badge": "C++",
        "accent_color": "#38bdf8",
        "difficulty": "Core Engineering",
        "tagline": "Functions, references, pointers, OOP, and modern C++ used across VIT Pune FCP, OOP, and embedded firmware.",
        "order": 1,
        "topics": [
            {
                "title": "Basics, Variables & I/O",
                "slug": "cpp-basics-io",
                "order": 1,
                "duration_minutes": 12,
                "summary": "Understand C++ program structure, fundamental data types, constants, namespaces, and cin/cout streams.",
                "explanation": (
                    "Every C++ program starts execution in `main()`. Using `#include <iostream>`, you read input with `std::cin >> x` and print output with `std::cout << x`.\n\n"
                    "Always initialize variables when declaring them, prefer `const` or `constexpr` for fixed values, and use `auto` when the compiler can clearly deduce the type from the initializer."
                ),
                "key_points": [
                    "`std::cout` uses `<<` (insertion) while `std::cin` uses `>>` (extraction).",
                    "Prefer `'\\n'` over `std::endl` in tight loops because `std::endl` forces a buffer flush.",
                    "`const` prevents accidental reassignment after initialization.",
                    "`getline(std::cin, name)` reads a full line including spaces, unlike `cin >> name`.",
                ],
                "code_example": (
                    "#include <iostream>\n"
                    "#include <string>\n\n"
                    "int main() {\n"
                    "    const double pi = 3.14159;\n"
                    "    std::string branch = \"VIT Pune CSE\";\n"
                    "    int semester = 3;\n\n"
                    "    std::cout << branch << \" | Sem \" << semester << '\\n';\n"
                    "    std::cout << \"Pi approx: \" << pi << '\\n';\n"
                    "    return 0;\n"
                    "}"
                ),
                "code_output": "VIT Pune CSE | Sem 3\nPi approx: 3.14159",
                "questions": [
                    {
                        "question": "Which operator is used with `std::cout` to send output to the console?",
                        "code_snippet": "",
                        "options": [">>", "<<", "::", "->"],
                        "correct_index": 1,
                        "explanation": "`<<` is the stream insertion operator used with `std::cout`, whereas `>>` is the extraction operator used with `std::cin`.",
                    },
                    {
                        "question": "What happens when you try to compile this code?",
                        "code_snippet": "const int maxScore = 100;\nmaxScore = 120;\nstd::cout << maxScore;",
                        "options": [
                            "Prints 120",
                            "Prints 100",
                            "Compilation error because maxScore is const",
                            "Undefined runtime crash",
                        ],
                        "correct_index": 2,
                        "explanation": "Declaring a variable `const` makes it read-only after initialization, so reassigning it causes a compile-time error.",
                    },
                    {
                        "question": "If the user types `Krishna Mhetre` and presses Enter, what does `name` hold after `std::cin >> name;`?",
                        "code_snippet": "std::string name;\nstd::cin >> name;",
                        "options": [
                            "\"Krishna Mhetre\"",
                            "\"Krishna\"",
                            "\"Mhetre\"",
                            "Empty string",
                        ],
                        "correct_index": 1,
                        "explanation": "The `>>` operator stops reading at whitespace. To read a full line with spaces, use `std::getline(std::cin, name)`.",
                    },
                    {
                        "question": "Why is `'\\n'` often preferred over `std::endl` for regular line breaks?",
                        "code_snippet": "",
                        "options": [
                            "std::endl only works in C, not C++",
                            "'\\n' prints a newline without flushing the output buffer every time",
                            "std::endl adds two blank lines",
                            "'\\n' automatically converts integers to strings",
                        ],
                        "correct_index": 1,
                        "explanation": "`std::endl` writes a newline AND flushes the output stream, which adds unnecessary I/O overhead when printing many lines.",
                    },
                ],
            },
            {
                "title": "Control Flow & Loops",
                "slug": "cpp-control-flow",
                "order": 2,
                "duration_minutes": 14,
                "summary": "Master `if / else if`, `switch`, `for`, range-based `for`, `while`, `do-while`, and `break` vs `continue`.",
                "explanation": (
                    "Control flow determines which statements execute and how many times. Use `switch` when branching on discrete integer or `enum` values, remembering `break;` at the end of each case to avoid unintentional fallthrough.\n\n"
                    "Modern C++ (C++11+) encourages range-based `for (const auto& item : container)` when iterating over arrays or vectors, keeping code clean and preventing out-of-bounds bugs."
                ),
                "key_points": [
                    "`do-while` checks its condition after the loop body, so it always runs at least once.",
                    "Omitting `break` inside a `switch` causes fallthrough into the next case.",
                    "`continue` skips the rest of the current iteration and moves to the next loop step.",
                    "Using `const auto&` in a range-based `for` avoids copying elements.",
                ],
                "code_example": (
                    "#include <iostream>\n"
                    "#include <vector>\n\n"
                    "int main() {\n"
                    "    std::vector<int> marks = {82, 91, 76, 95};\n"
                    "    int sum = 0;\n"
                    "    for (const int m : marks) {\n"
                    "        if (m < 80) continue;\n"
                    "        sum += m;\n"
                    "    }\n"
                    "    std::cout << \"High marks sum: \" << sum << '\\n';\n"
                    "}"
                ),
                "code_output": "High marks sum: 268",
                "questions": [
                    {
                        "question": "What does the following C++ snippet print?",
                        "code_snippet": "int x = 2;\nswitch (x) {\n  case 1: std::cout << \"A\";\n  case 2: std::cout << \"B\";\n  case 3: std::cout << \"C\"; break;\n  default: std::cout << \"D\";\n}",
                        "options": ["B", "BC", "BCD", "A"],
                        "correct_index": 1,
                        "explanation": "Execution jumps to `case 2`, prints `B`, falls through to `case 3` because there is no `break`, prints `C`, and then exits at `break;`.",
                    },
                    {
                        "question": "Which loop is guaranteed to execute its body at least one time even if the condition is initially false?",
                        "code_snippet": "",
                        "options": ["for", "while", "do-while", "range-based for"],
                        "correct_index": 2,
                        "explanation": "A `do-while` loop evaluates its condition at the bottom after running the body once.",
                    },
                    {
                        "question": "What is printed by this loop?",
                        "code_snippet": "for (int i = 1; i <= 5; i++) {\n  if (i == 3) continue;\n  if (i == 5) break;\n  std::cout << i << \" \";\n}",
                        "options": ["1 2 3 4 ", "1 2 4 ", "1 2 4 5 ", "1 2 "],
                        "correct_index": 1,
                        "explanation": "`i=3` is skipped by `continue`, and `i=5` terminates the loop via `break` before printing.",
                    },
                    {
                        "question": "Which range-based `for` header lets you read elements of a `std::vector<std::string>` without making copies or modifying them?",
                        "code_snippet": "",
                        "options": [
                            "for (auto s : vec)",
                            "for (const auto& s : vec)",
                            "for (auto* s : vec)",
                            "for (int s : vec)",
                        ],
                        "correct_index": 1,
                        "explanation": "`const auto&` binds each element by constant reference — zero copying and read-only safety.",
                    },
                ],
            },
            {
                "title": "Functions & Overloading",
                "slug": "cpp-functions",
                "order": 3,
                "duration_minutes": 18,
                "summary": "Write modular C++ functions using declarations, pass-by-value vs pass-by-reference, default arguments, and function overloading.",
                "explanation": (
                    "Functions let you break engineering code into reusable, testable blocks. Every function has a **return type**, **name**, **parameter list**, and **body**.\n\n"
                    "By default, C++ passes arguments **by value** (a copy is made). Adding `&` passes **by reference**, allowing the function to modify the caller's variable or avoid expensive copies (use `const T&` for read-only large objects).\n\n"
                    "C++ also supports **default arguments** (must be trailing parameters from right to left) and **function overloading** — defining multiple functions with the same name as long as their parameter types or counts differ."
                ),
                "key_points": [
                    "Pass-by-value (`int x`) modifies only a local copy; pass-by-reference (`int& x`) modifies the original variable.",
                    "Default parameter values must appear on the rightmost parameters (`void log(int a, int b = 10)`).",
                    "Function overloading distinguishes functions by parameter types/count — NOT by return type alone.",
                    "A function prototype (`int add(int, int);`) lets you call a function before its full definition.",
                ],
                "code_example": (
                    "#include <iostream>\n\n"
                    "// Function overloading: same name, different parameter types\n"
                    "int area(int side) {\n"
                    "    return side * side;\n"
                    "}\n\n"
                    "double area(double w, double h = 1.0) { // default argument\n"
                    "    return w * h;\n"
                    "}\n\n"
                    "// Pass by reference modifies caller's variable\n"
                    "void scaleByTwo(int& val) {\n"
                    "    val *= 2;\n"
                    "}\n\n"
                    "int main() {\n"
                    "    int x = 5;\n"
                    "    scaleByTwo(x);\n"
                    "    std::cout << \"x=\" << x << \", sq=\" << area(4) << \", rect=\" << area(3.5) << '\\n';\n"
                    "}"
                ),
                "code_output": "x=10, sq=16, rect=3.5",
                "questions": [
                    {
                        "question": "What does the following C++ program output?",
                        "code_snippet": "void update(int a, int& b) {\n  a += 10;\n  b += 10;\n}\nint main() {\n  int x = 5, y = 5;\n  update(x, y);\n  std::cout << x << \" \" << y;\n}",
                        "options": ["15 15", "5 15", "15 5", "5 5"],
                        "correct_index": 1,
                        "explanation": "`a` is passed by value (copy), so `x` stays `5`. `b` is passed by reference (`int&`), so `y` becomes `15`.",
                    },
                    {
                        "question": "Which two function declarations CANNOT coexist as valid overloads in the same scope?",
                        "code_snippet": "",
                        "options": [
                            "int calc(int a); and double calc(double a);",
                            "int calc(int a); and int calc(int a, int b);",
                            "int calc(int a); and double calc(int a);",
                            "void print(int a); and void print(const std::string& s);",
                        ],
                        "correct_index": 2,
                        "explanation": "C++ cannot overload functions based solely on return type (`int calc(int)` vs `double calc(int)` causes a redeclaration error).",
                    },
                    {
                        "question": "Which default-argument function signature is valid in C++?",
                        "code_snippet": "",
                        "options": [
                            "int power(int base = 2, int exp);",
                            "int power(int base, int exp = 2);",
                            "int power(int base = 2, int exp, int mod = 10);",
                            "void show(int& x = 5);",
                        ],
                        "correct_index": 1,
                        "explanation": "Default arguments must be placed consecutively at the right end of the parameter list (and a non-const `int&` cannot bind to literal `5`).",
                    },
                    {
                        "question": "Why should you pass a large `std::string` as `const std::string& text` instead of `std::string text`?",
                        "code_snippet": "",
                        "options": [
                            "It lets the function freely modify the caller's string",
                            "It avoids copying the string while guaranteeing the function won't mutate it",
                            "C++ forbids passing std::string by value",
                            "It automatically converts the string to lowercase",
                        ],
                        "correct_index": 1,
                        "explanation": "`const &` passes a read-only reference in O(1) without allocating and copying the entire string.",
                    },
                    {
                        "question": "What is the output of this code using function prototypes and default values?",
                        "code_snippet": "int compute(int a, int b = 3);\nint main() {\n  std::cout << compute(4) + compute(2, 5);\n}\nint compute(int a, int b) { return a * b; }",
                        "options": ["14", "22", "19", "Compilation error"],
                        "correct_index": 1,
                        "explanation": "`compute(4)` uses `b=3` -> `12`. `compute(2, 5)` -> `10`. Total `12 + 10 = 22`.",
                    },
                ],
            },
            {
                "title": "Pointers & References",
                "slug": "cpp-pointers-references",
                "order": 4,
                "duration_minutes": 16,
                "summary": "Demystify memory addresses, dereferencing `*`, address-of `&`, `nullptr`, and when to choose references over raw pointers.",
                "explanation": (
                    "A **pointer** stores the memory address of another variable (`int* ptr = &x;`), can be reassigned, and can hold `nullptr`.\n\n"
                    "A **reference** (`int& ref = x;`) is an alias to an existing variable — it must be initialized when declared and cannot be rebound to a different object."
                ),
                "key_points": [
                    "`&x` gets the address of `x`; `*ptr` dereferences the pointer to read/write the target value.",
                    "Always initialize unused pointers to `nullptr` and check before dereferencing.",
                    "Prefer references when a value always exists; use pointers when nullability or reseating is needed.",
                ],
                "code_example": (
                    "#include <iostream>\n\n"
                    "int main() {\n"
                    "    int voltage = 5;\n"
                    "    int* ptr = &voltage;\n"
                    "    int& alias = voltage;\n\n"
                    "    *ptr = 12;\n"
                    "    alias += 3;\n"
                    "    std::cout << \"voltage = \" << voltage << '\\n';\n"
                    "}"
                ),
                "code_output": "voltage = 15",
                "questions": [
                    {
                        "question": "What does this snippet output?",
                        "code_snippet": "int a = 10;\nint* p = &a;\n*p = 25;\nstd::cout << a;",
                        "options": ["Memory address of a", "10", "25", "Compilation error"],
                        "correct_index": 2,
                        "explanation": "`p` points to `a`, so `*p = 25` updates the value stored in `a` to `25`.",
                    },
                    {
                        "question": "Which statement about C++ references (`int& r`) is TRUE?",
                        "code_snippet": "",
                        "options": [
                            "A reference can be left uninitialized and assigned later",
                            "A reference can be set to nullptr",
                            "A reference must be initialized at declaration and stays bound to that object",
                            "Dereferencing a reference requires the * operator",
                        ],
                        "correct_index": 2,
                        "explanation": "References cannot be null, cannot be uninitialized, and cannot be rebound after initialization.",
                    },
                    {
                        "question": "What keyword should modern C++ code use for a null pointer instead of `NULL` or `0`?",
                        "code_snippet": "",
                        "options": ["null", "None", "nullptr", "void*"],
                        "correct_index": 2,
                        "explanation": "`nullptr` (since C++11) has its own `std::nullptr_t` type and avoids overload ambiguity with integer `0`.",
                    },
                    {
                        "question": "If `arr` is `int arr[3] = {10, 20, 30};` and `int* p = arr;`, what is `*(p + 2)`?",
                        "code_snippet": "",
                        "options": ["12", "20", "30", "Undefined"],
                        "correct_index": 2,
                        "explanation": "Pointer arithmetic scales by `sizeof(int)`, so `p + 2` points to `arr[2]`, whose value is `30`.",
                    },
                ],
            },
            {
                "title": "Classes, Objects & OOP",
                "slug": "cpp-classes-oop",
                "order": 5,
                "duration_minutes": 18,
                "summary": "Build clean C++ classes with private members, constructors, member initializer lists, `const` methods, and inheritance.",
                "explanation": (
                    "Classes bundle data (attributes) and behavior (methods) into a custom type. In a `class`, members default to `private` (in a `struct`, they default to `public`).\n\n"
                    "Use constructors with member initializer lists (`Sensor(int pin) : pin_(pin) {}`) to initialize objects cleanly, and mark getter methods `const` so they can be called on `const` objects."
                ),
                "key_points": [
                    "Class members default to `private`; struct members default to `public`.",
                    "Constructors run automatically when an object is created and have no return type.",
                    "Initializer lists initialize members directly rather than default-constructing then assigning.",
                    "Mark non-mutating methods `const` (e.g., `int getPin() const`).",
                ],
                "code_example": (
                    "#include <iostream>\n"
                    "#include <string>\n\n"
                    "class Sensor {\n"
                    "private:\n"
                    "    std::string id_;\n"
                    "    double reading_;\n"
                    "public:\n"
                    "    Sensor(std::string id, double r) : id_(std::move(id)), reading_(r) {}\n"
                    "    double value() const { return reading_; }\n"
                    "    void calibrate(double offset) { reading_ += offset; }\n"
                    "};\n\n"
                    "int main() {\n"
                    "    Sensor dht(\"DHT22\", 26.5);\n"
                    "    dht.calibrate(0.5);\n"
                    "    std::cout << dht.value() << \" C\\n\";\n"
                    "}"
                ),
                "code_output": "27 C",
                "questions": [
                    {
                        "question": "In C++, what is the default access level for members declared inside a `class` without an access specifier?",
                        "code_snippet": "",
                        "options": ["public", "private", "protected", "static"],
                        "correct_index": 1,
                        "explanation": "Members of a `class` default to `private`, whereas members of a `struct` default to `public`.",
                    },
                    {
                        "question": "Why do we put `const` at the end of a member function like `double value() const`?",
                        "code_snippet": "",
                        "options": [
                            "It makes the return value immutable globally",
                            "It promises the method won't modify member variables, allowing calls on const objects",
                            "It prevents the method from being inherited",
                            "It forces compile-time evaluation",
                        ],
                        "correct_index": 1,
                        "explanation": "A `const` member function cannot modify non-mutable fields of `this`, so it works safely on `const` references/objects.",
                    },
                    {
                        "question": "Which statement about a C++ constructor is TRUE?",
                        "code_snippet": "",
                        "options": [
                            "A constructor must have return type `void`",
                            "A constructor has the exact same name as the class and no return type",
                            "A class can only ever have one constructor",
                            "Constructors are always private",
                        ],
                        "correct_index": 1,
                        "explanation": "Constructors share the class name, specify no return type (not even `void`), and can be overloaded.",
                    },
                    {
                        "question": "What does `~Sensor()` represent in a C++ class?",
                        "code_snippet": "",
                        "options": [
                            "Bitwise NOT operator",
                            "Copy constructor",
                            "Destructor called when the object goes out of scope or is deleted",
                            "Static initializer",
                        ],
                        "correct_index": 2,
                        "explanation": "The tilde `~ClassName()` declares the destructor responsible for releasing resources when the object's lifetime ends.",
                    },
                ],
            },
        ],
    },
    {
        "name": "C Programming",
        "slug": "c-lang",
        "badge": "C",
        "accent_color": "#06b6d4",
        "difficulty": "Foundations",
        "tagline": "Format specifiers, functions, memory pointers, strings, and structs for first-year programming & microcontroller labs.",
        "order": 2,
        "topics": [
            {
                "title": "Syntax, Format Specifiers & Operators",
                "slug": "c-syntax-specifiers",
                "order": 1,
                "duration_minutes": 12,
                "summary": "Master `printf`/`scanf`, format specifiers (`%d`, `%f`, `%c`, `%s`), integer division, and `sizeof`.",
                "explanation": (
                    "C gives you direct control over data representation. When calling `scanf`, always pass the memory address of scalar variables using `&` (e.g. `scanf(\"%d\", &age);`), except for character arrays (`char name[20]`) which already decay to pointers.\n\n"
                    "Remember that dividing two `int` values in C performs **integer division** (truncating the fractional part)."
                ),
                "key_points": [
                    "`%d` prints `int`, `%f` prints `float`/`double`, `%c` prints `char`, `%s` prints null-terminated strings.",
                    "`5 / 2` evaluates to `2`, whereas `5.0 / 2` evaluates to `2.5`.",
                    "`scanf(\"%d\", &n)` requires `&` so `scanf` can write into `n`'s memory address.",
                ],
                "code_example": (
                    "#include <stdio.h>\n\n"
                    "int main(void) {\n"
                    "    int a = 7, b = 2;\n"
                    "    printf(\"int div = %d\\n\", a / b);\n"
                    "    printf(\"float div = %.2f\\n\", (double)a / b);\n"
                    "    return 0;\n"
                    "}"
                ),
                "code_output": "int div = 3\nfloat div = 3.50",
                "questions": [
                    {
                        "question": "What does `printf(\"%d\", 9 / 4);` print in C?",
                        "code_snippet": "",
                        "options": ["2.25", "2", "3", "Compilation error"],
                        "correct_index": 1,
                        "explanation": "Both `9` and `4` are integers, so C performs integer division and truncates `2.25` to `2`.",
                    },
                    {
                        "question": "Which `scanf` call correctly reads an integer into `int marks;`?",
                        "code_snippet": "",
                        "options": [
                            "scanf(\"%d\", marks);",
                            "scanf(\"%d\", &marks);",
                            "scanf(\"%f\", &marks);",
                            "scanf(\"%d\", *marks);",
                        ],
                        "correct_index": 1,
                        "explanation": "`scanf` expects the pointer/address `&marks` along with `%d` for `int`.",
                    },
                    {
                        "question": "Which format specifier is used in `printf` to print a single character `char ch = 'V';`?",
                        "code_snippet": "",
                        "options": ["%s", "%d", "%c", "%ch"],
                        "correct_index": 2,
                        "explanation": "`%c` formats a single `char` value, while `%s` expects a null-terminated `char*` string.",
                    },
                    {
                        "question": "What does `(double)5 / 2` evaluate to in C?",
                        "code_snippet": "double res = (double)5 / 2;",
                        "options": ["2.0", "2.5", "2", "3.0"],
                        "correct_index": 1,
                        "explanation": "Casting `5` to `double` promotes `2` to `double` as well, yielding floating-point `2.5`.",
                    },
                ],
            },
            {
                "title": "Functions & Storage Classes",
                "slug": "c-functions-storage",
                "order": 2,
                "duration_minutes": 15,
                "summary": "Understand C function prototypes, recursion on the call stack, and `static` vs local `auto` variables.",
                "explanation": (
                    "In C, declaring a `static` variable inside a function preserves its value across multiple calls to that function, even though its scope stays local to the function.\n\n"
                    "When writing recursive functions, always define a clear **base case** that returns without recursing, preventing stack overflow."
                ),
                "key_points": [
                    "Local `static` variables are initialized once and retain state between function calls.",
                    "C passes all arguments by value; to mutate a caller variable, pass its pointer (`int *p`).",
                    "Every recursive function needs a reachable base case.",
                ],
                "code_example": (
                    "#include <stdio.h>\n\n"
                    "int nextId(void) {\n"
                    "    static int id = 100;\n"
                    "    return ++id;\n"
                    "}\n\n"
                    "int main(void) {\n"
                    "    printf(\"%d %d %d\\n\", nextId(), nextId(), nextId());\n"
                    "    return 0;\n"
                    "}"
                ),
                "code_output": "101 102 103",
                "questions": [
                    {
                        "question": "What does this C code print?",
                        "code_snippet": "int counter(void) {\n  static int c = 0;\n  c += 2;\n  return c;\n}\nint main(void) {\n  int a = counter();\n  int b = counter();\n  printf(\"%d %d\", a, b);\n}",
                        "options": ["2 2", "2 4", "0 2", "4 4"],
                        "correct_index": 1,
                        "explanation": "Because `c` is `static`, it is initialized to `0` once and retains `2` across calls, so `a` is `2` and `b` is `4`.",
                    },
                    {
                        "question": "If you want a C function `swap(a, b)` to swap two `int` variables in `main()`, how must its parameters be written?",
                        "code_snippet": "",
                        "options": [
                            "void swap(int a, int b)",
                            "void swap(int *a, int *b)",
                            "void swap(int &a, int &b)",
                            "int swap(int a, int b)",
                        ],
                        "correct_index": 1,
                        "explanation": "C does not have `&` reference parameters (that's C++). In C, you pass pointers `int *a, int *b` and swap `*a` and `*b`.",
                    },
                    {
                        "question": "What happens if a recursive C function has no reachable base case?",
                        "code_snippet": "",
                        "options": [
                            "The compiler converts it to a for loop",
                            "It returns 0 automatically",
                            "Infinite recursion leads to a stack overflow crash",
                            "It runs once and stops",
                        ],
                        "correct_index": 2,
                        "explanation": "Each recursive call pushes a stack frame; without a base case, the call stack runs out of memory (stack overflow).",
                    },
                    {
                        "question": "What is the default storage duration of an ordinary variable declared inside a C function without `static`?",
                        "code_snippet": "",
                        "options": ["Global lifetime", "Automatic (created on entry, destroyed on return)", "Register-locked", "Heap allocated"],
                        "correct_index": 1,
                        "explanation": "Local variables have `auto` storage duration by default and disappear when the function returns.",
                    },
                ],
            },
            {
                "title": "Arrays, Strings & Pointers",
                "slug": "c-arrays-strings-pointers",
                "order": 3,
                "duration_minutes": 16,
                "summary": "Work safely with zero-indexed arrays, null-terminated C strings (`'\\0'`), and pointer-to-array decay.",
                "explanation": (
                    "In C, strings are simply `char` arrays ending with the null character `'\\0'`. A 5-letter word like `\"Hello\"` requires at least **6 bytes** (`5` characters + `1` `'\\0'`).\n\n"
                    "When passed to a function, an array name decays into a pointer to its first element (`&arr[0]`), so always pass the array length separately."
                ),
                "key_points": [
                    "Always reserve `+1` byte in `char[]` buffers for the `'\\0'` null terminator.",
                    "`strlen(\"VIT\")` returns `3`, while `sizeof(\"VIT\")` returns `4` (includes `'\\0'`).",
                    "Never compare C strings with `s1 == s2` (that compares pointers); use `strcmp(s1, s2) == 0`.",
                ],
                "code_example": (
                    "#include <stdio.h>\n"
                    "#include <string.h>\n\n"
                    "int main(void) {\n"
                    "    char college[] = \"VIT\";\n"
                    "    printf(\"len=%zu, bytes=%zu\\n\", strlen(college), sizeof(college));\n"
                    "    return 0;\n"
                    "}"
                ),
                "code_output": "len=3, bytes=4",
                "questions": [
                    {
                        "question": "What is the minimum size of `char s[...]` needed to safely store the string `\"Pune\"`?",
                        "code_snippet": "",
                        "options": ["4", "5", "3", "8"],
                        "correct_index": 1,
                        "explanation": "`\"Pune\"` has 4 characters plus 1 null terminator `'\\0'`, requiring at least 5 bytes.",
                    },
                    {
                        "question": "How do you check if two C strings `a` and `b` have identical text?",
                        "code_snippet": "",
                        "options": ["a == b", "a.equals(b)", "strcmp(a, b) == 0", "strcpy(a, b) == 0"],
                        "correct_index": 2,
                        "explanation": "`strcmp(a, b)` returns `0` when the two null-terminated strings match character-for-character.",
                    },
                    {
                        "question": "What does `strlen(\"EDI\")` return?",
                        "code_snippet": "",
                        "options": ["2", "3", "4", "1"],
                        "correct_index": 1,
                        "explanation": "`strlen` counts characters up to (but not including) `'\\0'`, so `\"EDI\"` has length `3`.",
                    },
                    {
                        "question": "When you pass `int arr[10]` to `void process(int a[])`, what does `sizeof(a)` give inside `process`?",
                        "code_snippet": "",
                        "options": [
                            "40 (size of whole array)",
                            "10 (number of elements)",
                            "Size of an int pointer (e.g., 4 or 8 bytes) because arr decayed to a pointer",
                            "Compilation error",
                        ],
                        "correct_index": 2,
                        "explanation": "Array parameters decay to pointers (`int *a`), so `sizeof(a)` inside the function returns pointer size, not array byte size.",
                    },
                ],
            },
            {
                "title": "Structs & Dynamic Memory",
                "slug": "c-structs-memory",
                "order": 4,
                "duration_minutes": 15,
                "summary": "Group related fields with `struct` & `typedef`, access pointer fields via `->`, and manage heap memory with `malloc`/`free`.",
                "explanation": (
                    "`struct` bundles heterogeneous fields under one type. With a struct value `s`, access fields via `s.field`. With a pointer to a struct `p`, use the arrow operator `p->field` (shorthand for `(*p).field`).\n\n"
                    "Whenever you allocate heap memory with `malloc`, check for `NULL` and release it with `free` once finished."
                ),
                "key_points": [
                    "`s.member` for struct variables; `ptr->member` for struct pointers.",
                    "`typedef struct { ... } Student;` lets you write `Student s;` without repeating `struct`.",
                    "Every `malloc`/`calloc` should have a matching `free()` to avoid memory leaks.",
                ],
                "code_example": (
                    "#include <stdio.h>\n\n"
                    "typedef struct {\n"
                    "    int roll;\n"
                    "    float cgpa;\n"
                    "} Student;\n\n"
                    "int main(void) {\n"
                    "    Student s = {10857, 9.2f};\n"
                    "    Student *p = &s;\n"
                    "    printf(\"Roll %d -> %.1f\\n\", p->roll, p->cgpa);\n"
                    "    return 0;\n"
                    "}"
                ),
                "code_output": "Roll 10857 -> 9.2",
                "questions": [
                    {
                        "question": "If `Student *ptr = &s1;`, which expression accesses the `roll` field?",
                        "code_snippet": "",
                        "options": ["ptr.roll", "ptr->roll", "&ptr.roll", "ptr::roll"],
                        "correct_index": 1,
                        "explanation": "In C, pointers to structs use the arrow operator `->` (`ptr->roll`), equivalent to `(*ptr).roll`.",
                    },
                    {
                        "question": "Which standard header defines `malloc`, `calloc`, and `free`?",
                        "code_snippet": "",
                        "options": ["<stdio.h>", "<string.h>", "<stdlib.h>", "<math.h>"],
                        "correct_index": 2,
                        "explanation": "Dynamic heap allocation utilities (`malloc`, `calloc`, `realloc`, `free`) live in `<stdlib.h>`.",
                    },
                    {
                        "question": "What happens if `malloc` cannot satisfy a memory request?",
                        "code_snippet": "",
                        "options": [
                            "It throws a C++ exception",
                            "It returns NULL",
                            "It returns 0xFFFF",
                            "It automatically calls free()",
                        ],
                        "correct_index": 1,
                        "explanation": "On allocation failure, `malloc` returns `NULL`, which your code should check before dereferencing.",
                    },
                    {
                        "question": "Why do C programmers wrap structs with `typedef`?",
                        "code_snippet": "",
                        "options": [
                            "To make fields private",
                            "To allow declaring variables as `Student s;` instead of `struct Student s;`",
                            "To allocate the struct on the heap automatically",
                            "To enable function overloading",
                        ],
                        "correct_index": 1,
                        "explanation": "`typedef` introduces a clean type alias so you don't need to repeat the `struct` keyword everywhere.",
                    },
                ],
            },
        ],
    },
    {
        "name": "Python",
        "slug": "python",
        "badge": "PY",
        "accent_color": "#10b981",
        "difficulty": "Beginner Friendly",
        "tagline": "Clean syntax, collections, functions, file handling, and OOP for Django, Raspberry Pi, and lab automation.",
        "order": 3,
        "topics": [
            {
                "title": "Collections: Lists, Tuples, Sets & Dicts",
                "slug": "py-collections",
                "order": 1,
                "duration_minutes": 14,
                "summary": "Pick the right Python built-in container, master slicing `[start:stop:step]`, and avoid shallow-copy traps.",
                "explanation": (
                    "Python's four core collections solve different needs:\n"
                    "- `list` (`[1, 2, 3]`): ordered, mutable sequence\n"
                    "- `tuple` (`(1, 2)`): ordered, immutable sequence\n"
                    "- `set` (`{1, 2}`): unordered, unique elements with fast `in` checks\n"
                    "- `dict` (`{'a': 1}`): key-value mapping"
                ),
                "key_points": [
                    "Tuples are immutable — you cannot append or reassign elements after creation.",
                    "`s = {}` creates an empty `dict`, NOT an empty set (use `set()` for an empty set).",
                    "Slicing `items[1:4]` includes index `1` and stops BEFORE index `4`.",
                ],
                "code_example": (
                    "nums = [10, 20, 30, 40, 50]\n"
                    "print(\"Slice:\", nums[1:4])\n"
                    "print(\"Reversed:\", nums[::-1])\n"
                    "unique = set([1, 2, 2, 3])\n"
                    "print(\"Unique count:\", len(unique))"
                ),
                "code_output": "Slice: [20, 30, 40]\nReversed: [50, 40, 30, 20, 10]\nUnique count: 3",
                "questions": [
                    {
                        "question": "What is the type of `x = {}` in Python?",
                        "code_snippet": "",
                        "options": ["set", "dict", "tuple", "list"],
                        "correct_index": 1,
                        "explanation": "Empty curly braces `{}` create an empty dictionary (`dict`). Use `set()` to create an empty set.",
                    },
                    {
                        "question": "What does `[10, 20, 30, 40][1:3]` return?",
                        "code_snippet": "",
                        "options": ["[10, 20, 30]", "[20, 30]", "[20, 30, 40]", "[10, 20]"],
                        "correct_index": 1,
                        "explanation": "Slicing `start:stop` is inclusive of `start` (index 1 -> `20`) and exclusive of `stop` (index 3 -> stops at `30`).",
                    },
                    {
                        "question": "Which Python built-in collection is immutable after creation?",
                        "code_snippet": "",
                        "options": ["list", "dict", "set", "tuple"],
                        "correct_index": 3,
                        "explanation": "A `tuple` cannot have items added, removed, or reassigned after creation.",
                    },
                    {
                        "question": "What does `a = [1, 2]; b = a; b.append(3); print(a)` output?",
                        "code_snippet": "",
                        "options": ["[1, 2]", "[1, 2, 3]", "[3]", "Error"],
                        "correct_index": 1,
                        "explanation": "`b = a` binds both names to the same list object in memory, so mutating `b` mutates `a`. Use `a.copy()` for a shallow copy.",
                    },
                ],
            },
            {
                "title": "Loops & Comprehensions",
                "slug": "py-loops-comprehensions",
                "order": 2,
                "duration_minutes": 14,
                "summary": "Write Pythonic loops with `enumerate()`, `zip()`, and concise list/dict comprehensions.",
                "explanation": (
                    "Instead of tracking manual index counters (`i = 0`), Python provides `enumerate(seq)` to yield `(index, item)` pairs and `zip(a, b)` to iterate two sequences in lockstep.\n\n"
                    "List comprehensions like `[x * x for x in range(5) if x % 2 == 0]` express map + filter cleanly in a single readable line."
                ),
                "key_points": [
                    "`range(1, 5)` yields `1, 2, 3, 4` (stops before `5`).",
                    "`enumerate(items, start=1)` gives 1-based indices cleanly.",
                    "`[expr for x in iterable if cond]` builds a new list concisely.",
                ],
                "code_example": (
                    "names = [\"Aarav\", \"Diya\", \"Rohan\"]\n"
                    "for idx, name in enumerate(names, start=1):\n"
                    "    print(f\"{idx}. {name}\")\n\n"
                    "evens = [x * x for x in range(6) if x % 2 == 0]\n"
                    "print(\"Even squares:\", evens)"
                ),
                "code_output": "1. Aarav\n2. Diya\n3. Rohan\nEven squares: [0, 4, 16]",
                "questions": [
                    {
                        "question": "What does `[x * 2 for x in range(4) if x > 1]` evaluate to?",
                        "code_snippet": "",
                        "options": ["[0, 2, 4, 6]", "[4, 6]", "[2, 4, 6]", "[4, 6, 8]"],
                        "correct_index": 1,
                        "explanation": "`range(4)` gives `0, 1, 2, 3`. Filtering `x > 1` leaves `2, 3`; multiplying by 2 produces `[4, 6]`.",
                    },
                    {
                        "question": "What does `list(range(2, 10, 3))` produce?",
                        "code_snippet": "",
                        "options": ["[2, 5, 8]", "[2, 5, 8, 10]", "[2, 3, 10]", "[3, 6, 9]"],
                        "correct_index": 0,
                        "explanation": "Starting at 2 and stepping by 3 while `< 10` yields `2, 5, 8`.",
                    },
                    {
                        "question": "Which built-in function pairs elements from two lists `keys` and `vals` position-by-position?",
                        "code_snippet": "",
                        "options": ["enumerate()", "zip()", "map()", "join()"],
                        "correct_index": 1,
                        "explanation": "`zip(keys, vals)` yields `(keys[0], vals[0]), (keys[1], vals[1]), ...` until the shorter iterable ends.",
                    },
                    {
                        "question": "What does `for i, v in enumerate(['a', 'b'])` yield on the first iteration?",
                        "code_snippet": "",
                        "options": ["('a', 0)", "(0, 'a')", "(1, 'a')", "'a'"],
                        "correct_index": 1,
                        "explanation": "`enumerate` yields `(index, value)` starting from `0` by default.",
                    },
                ],
            },
            {
                "title": "Functions, *args, **kwargs & Lambdas",
                "slug": "py-functions",
                "order": 3,
                "duration_minutes": 16,
                "summary": "Write flexible Python functions, understand default-mutable pitfalls, `*args`/`**kwargs`, and `lambda` expressions.",
                "explanation": (
                    "Python functions are first-class objects defined with `def`. Watch out for one classic Python pitfall: **never use a mutable object like `[]` or `{}` as a default argument**, because default arguments are evaluated once at function definition time!\n\n"
                    "Use `*args` to collect extra positional arguments into a `tuple`, and `**kwargs` to collect extra keyword arguments into a `dict`."
                ),
                "key_points": [
                    "Default arguments should use `None` instead of `[]`: `def add(item, bag=None):`.",
                    "`*args` captures extra positional arguments as a `tuple`; `**kwargs` captures keyword arguments as a `dict`.",
                    "`lambda x: x * 2` creates an anonymous single-expression function.",
                ],
                "code_example": (
                    "def log_sensor(name, *readings, unit=\"C\"):\n"
                    "    avg = sum(readings) / len(readings)\n"
                    "    return f\"{name}: {avg:.1f} {unit}\"\n\n"
                    "print(log_sensor(\"ESP32-Temp\", 26.2, 26.8, 27.0))"
                ),
                "code_output": "ESP32-Temp: 26.7 C",
                "questions": [
                    {
                        "question": "What does this Python snippet print?",
                        "code_snippet": "def add_item(x, items=[]):\n  items.append(x)\n  return items\n\nprint(add_item(1))\nprint(add_item(2))",
                        "options": ["[1] then [2]", "[1] then [1, 2]", "[1] then Error", "[] then [2]"],
                        "correct_index": 1,
                        "explanation": "Default mutable arguments are created once when `def` runs, so both calls share the same list `[1, 2]`. Always use `items=None`.",
                    },
                    {
                        "question": "Inside `def f(*args, **kwargs):`, what types are `args` and `kwargs`?",
                        "code_snippet": "",
                        "options": [
                            "list and set",
                            "tuple and dict",
                            "dict and tuple",
                            "set and list",
                        ],
                        "correct_index": 1,
                        "explanation": "`*args` packs positional arguments into a `tuple`, and `**kwargs` packs keyword arguments into a `dict`.",
                    },
                    {
                        "question": "What does `(lambda x, y=3: x + y)(5)` evaluate to?",
                        "code_snippet": "",
                        "options": ["8", "5", "15", "TypeError"],
                        "correct_index": 0,
                        "explanation": "`x` gets `5` and `y` defaults to `3`, returning `5 + 3 = 8`.",
                    },
                    {
                        "question": "If a Python function executes `return` with no expression (or reaches the end without `return`), what value does it return?",
                        "code_snippet": "",
                        "options": ["0", "False", "None", "Empty string"],
                        "correct_index": 2,
                        "explanation": "Every Python function implicitly returns `None` if no explicit value is returned.",
                    },
                ],
            },
            {
                "title": "Object-Oriented Python",
                "slug": "py-oop",
                "order": 4,
                "duration_minutes": 16,
                "summary": "Create classes with `__init__`, `self`, inheritance, `super()`, and dunder methods like `__str__`.",
                "explanation": (
                    "In Python classes, `self` represents the current instance and must be the first parameter of instance methods. `__init__` initializes instance attributes.\n\n"
                    "Subclasses inherit with `class Child(Parent):` and delegate parent initialization via `super().__init__(...)`."
                ),
                "key_points": [
                    "Instance attributes belong to `self.attr`, while class attributes are shared across all instances.",
                    "`__str__` defines the human-readable output when `print(obj)` is called.",
                    "Use `super().__init__(...)` inside subclass `__init__` methods.",
                ],
                "code_example": (
                    "class Device:\n"
                    "    def __init__(self, name):\n"
                    "        self.name = name\n"
                    "    def status(self):\n"
                    "        return f\"{self.name} online\"\n\n"
                    "class SensorNode(Device):\n"
                    "    def __init__(self, name, pin):\n"
                    "        super().__init__(name)\n"
                    "        self.pin = pin\n\n"
                    "node = SensorNode(\"Ultrasonic\", 14)\n"
                    "print(node.status(), \"on GPIO\", node.pin)"
                ),
                "code_output": "Ultrasonic online on GPIO 14",
                "questions": [
                    {
                        "question": "What is the purpose of `__init__` in a Python class?",
                        "code_snippet": "",
                        "options": [
                            "It destroys the object when deleted",
                            "It initializes a newly created instance's attributes",
                            "It marks a module as a package",
                            "It makes attributes private",
                        ],
                        "correct_index": 1,
                        "explanation": "`__init__` is Python's initializer method called automatically right after an instance is created.",
                    },
                    {
                        "question": "What does `super()` do inside a subclass method?",
                        "code_snippet": "",
                        "options": [
                            "Deletes the parent class",
                            "Calls a method (like __init__) from the parent/superclass",
                            "Converts all methods to static methods",
                            "Exports the class globally",
                        ],
                        "correct_index": 1,
                        "explanation": "`super()` returns a proxy object delegating method calls to the parent class in the inheritance hierarchy.",
                    },
                    {
                        "question": "Why does calling `obj.greet()` work when the definition is `def greet(self):` with 1 parameter?",
                        "code_snippet": "",
                        "options": [
                            "Python ignores the first parameter",
                            "Python automatically passes `obj` as the `self` argument",
                            "self is a global keyword",
                            "It only works if greet is @staticmethod",
                        ],
                        "correct_index": 1,
                        "explanation": "Calling a method on an instance automatically binds that instance as the first argument (`self`).",
                    },
                    {
                        "question": "Which dunder method controls what `print(my_obj)` displays?",
                        "code_snippet": "",
                        "options": ["__init__", "__str__", "__len__", "__call__"],
                        "correct_index": 1,
                        "explanation": "`print()` invokes `str(my_obj)`, which calls the class's `__str__` method if defined.",
                    },
                ],
            },
        ],
    },
    {
        "name": "Java",
        "slug": "java",
        "badge": "JAVA",
        "accent_color": "#f59e0b",
        "difficulty": "OOP & Backend",
        "tagline": "Strong typing, methods, inheritance, interfaces, and Collections for software engineering courses.",
        "order": 4,
        "topics": [
            {
                "title": "Types, Strings & Comparison",
                "slug": "java-types-strings",
                "order": 1,
                "duration_minutes": 13,
                "summary": "Distinguish primitive types from object references, understand `String` immutability, and use `.equals()` properly.",
                "explanation": (
                    "Java has 8 primitive types (`int`, `double`, `boolean`, `char`, etc.) and reference types (`String`, `ArrayList`, custom classes). Because `String` is an immutable object, `==` compares **object references** while `.equals()` compares **actual characters**."
                ),
                "key_points": [
                    "Always compare Java `String` values with `a.equals(b)`, never `a == b`.",
                    "`String` is immutable: `s.toUpperCase()` returns a new String rather than mutating `s`.",
                    "`final` creates a constant variable whose value or reference cannot be reassigned.",
                ],
                "code_example": (
                    "String a = new String(\"VIT\");\n"
                    "String b = new String(\"VIT\");\n"
                    "System.out.println(a == b);      // false (different objects)\n"
                    "System.out.println(a.equals(b)); // true  (same content)"
                ),
                "code_output": "false\ntrue",
                "questions": [
                    {
                        "question": "Why does `a.equals(b)` return `true` while `a == b` can return `false` for two `String` objects holding `\"Hello\"`?",
                        "code_snippet": "",
                        "options": [
                            "`==` checks length only",
                            "`==` compares memory references while `.equals()` compares text content",
                            "`.equals()` ignores case automatically",
                            "`==` is illegal on Strings in Java",
                        ],
                        "correct_index": 1,
                        "explanation": "On reference types, `==` tests whether two variables point to the exact same object in memory; `.equals()` checks value equality.",
                    },
                    {
                        "question": "What does this Java snippet print?",
                        "code_snippet": "String s = \"nerds\";\ns.toUpperCase();\nSystem.out.println(s);",
                        "options": ["NERDS", "nerds", "Nerds", "Compilation error"],
                        "correct_index": 1,
                        "explanation": "`String` is immutable in Java; `toUpperCase()` returns a new String that wasn't assigned back to `s`, so `s` stays `\"nerds\"`.",
                    },
                    {
                        "question": "Which keyword declares a constant in Java?",
                        "code_snippet": "",
                        "options": ["const", "readonly", "final", "static"],
                        "correct_index": 2,
                        "explanation": "In Java, `final` prevents reassignment of a variable (`const` is a reserved unused keyword).",
                    },
                    {
                        "question": "What is the default value of a `boolean` field inside a Java class if not explicitly initialized?",
                        "code_snippet": "",
                        "options": ["true", "false", "null", "0"],
                        "correct_index": 1,
                        "explanation": "Instance fields of type `boolean` default to `false` (note: local variables must be explicitly initialized before reading).",
                    },
                ],
            },
            {
                "title": "Methods, Static & Overloading",
                "slug": "java-methods",
                "order": 2,
                "duration_minutes": 14,
                "summary": "Separate `static` class methods from instance methods, understand method overloading, and Java's pass-by-value rules.",
                "explanation": (
                    "`static` methods belong to the class itself (`Math.max(3, 5)`), whereas instance methods require an object (`list.size()`).\n\n"
                    "Java passes everything **by value** — for objects, the reference value is copied, meaning a method can mutate fields of the passed object, but reassigning the parameter variable won't change the caller's variable."
                ),
                "key_points": [
                    "`static` methods cannot directly access non-static instance fields without an object reference.",
                    "Method overloading depends on parameter types/count/order, not return type.",
                    "`void` indicates a method returns nothing.",
                ],
                "code_example": (
                    "class Calculator {\n"
                    "    static int add(int a, int b) { return a + b; }\n"
                    "    static double add(double a, double b) { return a + b; }\n"
                    "}"
                ),
                "code_output": "Calculator.add(2, 3) -> 5\nCalculator.add(2.5, 1.5) -> 4.0",
                "questions": [
                    {
                        "question": "How can you call a `static` method `compute()` defined inside class `Helper`?",
                        "code_snippet": "",
                        "options": [
                            "You must always do `new Helper().compute()`",
                            "Directly via `Helper.compute()` without creating an instance",
                            "Only from a subclass",
                            "Only inside a constructor",
                        ],
                        "correct_index": 1,
                        "explanation": "`static` methods belong to the class and can be invoked directly as `ClassName.methodName()`.",
                    },
                    {
                        "question": "Can a `static` method like `main` directly read a non-static field `int count;` on the same class without an instance?",
                        "code_snippet": "",
                        "options": [
                            "Yes, always",
                            "No, because non-static fields belong to specific object instances",
                            "Yes, if count is private",
                            "Only if count equals 0",
                        ],
                        "correct_index": 1,
                        "explanation": "Non-static fields require an instance (`obj.count`) because no `this` reference exists inside a `static` context.",
                    },
                    {
                        "question": "Which statement describes method overloading in Java?",
                        "code_snippet": "",
                        "options": [
                            "A subclass replacing a parent method with the same signature",
                            "Multiple methods in the same class sharing a name with different parameter lists",
                            "Declaring a method inside another method",
                            "Making a method private",
                        ],
                        "correct_index": 1,
                        "explanation": "Overloading = same method name, different parameter signatures within the class (while overriding = subclass replacing parent method).",
                    },
                    {
                        "question": "What does `void` mean in `public static void main(String[] args)`?",
                        "code_snippet": "",
                        "options": [
                            "The method takes no arguments",
                            "The method does not return any value",
                            "The method is empty",
                            "The method cannot throw errors",
                        ],
                        "correct_index": 1,
                        "explanation": "`void` specifies that the method has no return value.",
                    },
                ],
            },
            {
                "title": "OOP, Inheritance & Interfaces",
                "slug": "java-oop-interfaces",
                "order": 3,
                "duration_minutes": 16,
                "summary": "Apply encapsulation, `extends` inheritance, `@Override` polymorphism, and `implements` interfaces.",
                "explanation": (
                    "Java supports single class inheritance (`class Dog extends Animal`) and multiple interface implementation (`class Sensor implements Readable, Calibratable`).\n\n"
                    "Always annotate overridden methods with `@Override` so the compiler verifies the signature matches the parent."
                ),
                "key_points": [
                    "A Java class can `extend` only ONE parent class, but can `implement` multiple interfaces.",
                    "`@Override` catches typos in overridden method signatures at compile time.",
                    "`super(...)` calls the parent constructor and must be the first statement in a subclass constructor.",
                ],
                "code_example": (
                    "interface Printable {\n"
                    "    void printInfo();\n"
                    "}\n"
                    "class Report implements Printable {\n"
                    "    public void printInfo() {\n"
                    "        System.out.println(\"VIT EDI Report Ready\");\n"
                    "    }\n"
                    "}"
                ),
                "code_output": "VIT EDI Report Ready",
                "questions": [
                    {
                        "question": "How many classes can a Java class directly `extend`, and how many interfaces can it `implement`?",
                        "code_snippet": "",
                        "options": [
                            "Multiple classes, 1 interface",
                            "1 class, multiple interfaces",
                            "Multiple classes, multiple interfaces",
                            "1 class, 1 interface",
                        ],
                        "correct_index": 1,
                        "explanation": "Java allows single class inheritance (`extends` 1 class) and multiple interface implementation (`implements A, B`).",
                    },
                    {
                        "question": "What is the benefit of adding the `@Override` annotation above an overridden method?",
                        "code_snippet": "",
                        "options": [
                            "It speeds up execution by 2x",
                            "The compiler verifies the method actually overrides a parent/interface method",
                            "It prevents subclasses from overriding it further",
                            "It makes the method static",
                        ],
                        "correct_index": 1,
                        "explanation": "`@Override` instructs the compiler to raise an error if your method name or parameters accidentally fail to match the parent signature.",
                    },
                    {
                        "question": "Which keyword prevents a class from being subclassed or a method from being overridden?",
                        "code_snippet": "",
                        "options": ["static", "private", "final", "abstract"],
                        "correct_index": 2,
                        "explanation": "A `final` class cannot be extended, and a `final` method cannot be overridden by subclasses.",
                    },
                    {
                        "question": "Where must `super(...)` be placed if called inside a subclass constructor?",
                        "code_snippet": "",
                        "options": [
                            "Anywhere in the constructor",
                            "As the very first statement",
                            "As the very last statement",
                            "Only inside an if block",
                        ],
                        "correct_index": 1,
                        "explanation": "Java requires the explicit `super(...)` constructor call to be the first statement in the subclass constructor.",
                    },
                ],
            },
        ],
    },
    {
        "name": "JavaScript",
        "slug": "javascript",
        "badge": "JS",
        "accent_color": "#eab308",
        "difficulty": "Web & Frontend",
        "tagline": "Modern ES6+ variables, arrow functions, closures, array methods, DOM events, and async/await.",
        "order": 5,
        "topics": [
            {
                "title": "let, const & Strict Equality (===)",
                "slug": "js-basics",
                "order": 1,
                "duration_minutes": 12,
                "summary": "Avoid `var` hoisting bugs, use block-scoped `const`/`let`, and prefer `===` over loose `==`.",
                "explanation": (
                    "Modern JavaScript uses `const` by default and `let` only when reassignment is required. Both are block-scoped (`{ ... }`), unlike legacy `var`.\n\n"
                    "Always prefer strict equality `===` because `==` performs implicit type coercion (`0 == '0'` is `true`, whereas `0 === '0'` is `false`)."
                ),
                "key_points": [
                    "`const` prevents variable reassignment, though properties inside a `const` object/array can still be mutated.",
                    "`===` checks both value and type with zero coercion.",
                    "Template literals use backticks: `` `Hello ${name}` ``.",
                ],
                "code_example": (
                    "const score = 10;\n"
                    "console.log(score === \"10\"); // false\n"
                    "console.log(score == \"10\");  // true (type coercion)\n"
                    "console.log(`Score: ${score}`);"
                ),
                "code_output": "false\ntrue\nScore: 10",
                "questions": [
                    {
                        "question": "What does `5 === \"5\"` evaluate to in JavaScript?",
                        "code_snippet": "",
                        "options": ["true", "false", "undefined", "TypeError"],
                        "correct_index": 1,
                        "explanation": "Strict equality `===` does not coerce types: `number` (`5`) !== `string` (`\"5\"`), so it returns `false`.",
                    },
                    {
                        "question": "What happens if you modify an array element on a `const` array: `const arr = [1, 2]; arr.push(3);`?",
                        "code_snippet": "",
                        "options": [
                            "TypeError: Assignment to constant variable",
                            "Works cleanly; arr becomes [1, 2, 3]",
                            "Silently ignored",
                            "SyntaxError",
                        ],
                        "correct_index": 1,
                        "explanation": "`const` prevents reassigning `arr = ...`, not mutating the contents of the array object itself.",
                    },
                    {
                        "question": "Which scope applies to variables declared with `let` and `const`?",
                        "code_snippet": "",
                        "options": ["Global scope only", "Block scope ({ ... })", "File scope only", "Dynamic scope"],
                        "correct_index": 1,
                        "explanation": "`let` and `const` are scoped to their enclosing `{ ... }` block (if, for, function), unlike `var`.",
                    },
                    {
                        "question": "Which syntax creates a template literal interpolating `branch`?",
                        "code_snippet": "",
                        "options": [
                            "\"Hello ${branch}\"",
                            "'Hello #{branch}'",
                            "`Hello ${branch}`",
                            "f\"Hello {branch}\"",
                        ],
                        "correct_index": 2,
                        "explanation": "JavaScript template literals are wrapped in backticks (`` ` ``) and interpolate expressions with `${...}`.",
                    },
                ],
            },
            {
                "title": "Functions, Arrow Syntax & Closures",
                "slug": "js-functions-closures",
                "order": 2,
                "duration_minutes": 15,
                "summary": "Write clean arrow functions, pass callbacks to `.map`/`.filter`, and understand how closures retain outer scope.",
                "explanation": (
                    "Arrow functions (`const sq = x => x * x;`) provide concise syntax and inherit `this` lexically from their surrounding scope.\n\n"
                    "A **closure** is formed whenever an inner function continues to reference variables from its outer function even after the outer function has returned."
                ),
                "key_points": [
                    "Concise arrow body `x => x + 1` implicitly returns without `{ return ... }`.",
                    "To implicitly return an object literal from an arrow function, wrap it in parentheses: `x => ({ val: x })`.",
                    "Closures let factory functions maintain private encapsulated state.",
                ],
                "code_example": (
                    "function makeCounter() {\n"
                    "    let count = 0;\n"
                    "    return () => ++count;\n"
                    "}\n"
                    "const next = makeCounter();\n"
                    "console.log(next(), next());"
                ),
                "code_output": "1 2",
                "questions": [
                    {
                        "question": "What does `[1, 2, 3].map(x => x * 10)` return?",
                        "code_snippet": "",
                        "options": ["[1, 2, 3]", "[10, 20, 30]", "60", "undefined"],
                        "correct_index": 1,
                        "explanation": "`.map()` transforms each element using the arrow function and returns a new array `[10, 20, 30]`.",
                    },
                    {
                        "question": "What does a closure allow an inner function to do?",
                        "code_snippet": "",
                        "options": [
                            "Stop event bubbling in CSS",
                            "Remember and access variables from its outer lexical scope even after the outer function returns",
                            "Compile JavaScript to C++",
                            "Freeze all global variables",
                        ],
                        "correct_index": 1,
                        "explanation": "Closures retain live bindings to outer-scope variables even after the outer function finishes executing.",
                    },
                    {
                        "question": "What does `const makeObj = x => { id: x }; makeObj(5);` return (watch out!)?",
                        "code_snippet": "",
                        "options": ["{ id: 5 }", "undefined", "5", "SyntaxError"],
                        "correct_index": 1,
                        "explanation": "Without parentheses `x => ({ id: x })`, `{ id: x }` is parsed as a function block with label `id:` and no `return`, returning `undefined`!",
                    },
                    {
                        "question": "Which array method keeps only elements where the callback returns truthy?",
                        "code_snippet": "",
                        "options": ["forEach()", "filter()", "findIndex()", "push()"],
                        "correct_index": 1,
                        "explanation": "`array.filter(fn)` builds a new array containing only items for which `fn(item)` returns truthy.",
                    },
                ],
            },
            {
                "title": "DOM Events & Async/Await",
                "slug": "js-dom-async",
                "order": 3,
                "duration_minutes": 15,
                "summary": "Select elements with `querySelector`, handle events cleanly, and fetch APIs using `async` / `await` and `try/catch`.",
                "explanation": (
                    "Modern frontend JS reads elements via `document.querySelector(...)` and attaches handlers with `addEventListener`. For network requests (`fetch`), `async` / `await` lets you write non-blocking asynchronous code that reads cleanly top-to-bottom."
                ),
                "key_points": [
                    "An `async` function always returns a `Promise`.",
                    "`await` pauses only inside its enclosing `async` function without freezing the browser UI.",
                    "`fetch()` resolves to a `Response`; call `await response.json()` to parse the JSON body.",
                ],
                "code_example": (
                    "async function loadResources() {\n"
                    "    const res = await fetch('/api/resources/');\n"
                    "    const data = await res.json();\n"
                    "    return data.resources;\n"
                    "}"
                ),
                "code_output": "Returns Promise resolving to resources array",
                "questions": [
                    {
                        "question": "What does an `async` function ALWAYS return in JavaScript?",
                        "code_snippet": "async function greet() { return 'Hi'; }",
                        "options": ["'Hi' string directly", "A Promise resolving to 'Hi'", "undefined", "An Array"],
                        "correct_index": 1,
                        "explanation": "Every `async` function wraps its return value inside a `Promise`.",
                    },
                    {
                        "question": "Which DOM method attaches a click handler without overwriting existing listeners on the element?",
                        "code_snippet": "",
                        "options": [
                            "el.onclick = fn",
                            "el.addEventListener('click', fn)",
                            "el.on('click', fn)",
                            "document.click(el, fn)",
                        ],
                        "correct_index": 1,
                        "explanation": "`addEventListener` allows multiple independent listeners on the same event, unlike assigning `el.onclick`.",
                    },
                    {
                        "question": "When using `await fetch(url)`, how do you parse the JSON response payload?",
                        "code_snippet": "",
                        "options": [
                            "JSON.parse(res)",
                            "await res.json()",
                            "res.body()",
                            "res.toJSON()",
                        ],
                        "correct_index": 1,
                        "explanation": "`res.json()` reads the response stream and returns a Promise resolving to the parsed JS object.",
                    },
                    {
                        "question": "How do you prevent a `<form>` submit event from reloading the page in an event listener?",
                        "code_snippet": "",
                        "options": [
                            "event.stopReload()",
                            "event.preventDefault()",
                            "return null",
                            "form.freeze()",
                        ],
                        "correct_index": 1,
                        "explanation": "Calling `event.preventDefault()` stops the browser's default form submission/navigation behavior.",
                    },
                ],
            },
        ],
    },
    {
        "name": "SQL",
        "slug": "sql",
        "badge": "SQL",
        "accent_color": "#a855f7",
        "difficulty": "Databases",
        "tagline": "Relational tables, SELECT filtering, JOINs, and GROUP BY aggregations for Django & backend projects.",
        "order": 6,
        "topics": [
            {
                "title": "SELECT, WHERE & Sorting",
                "slug": "sql-select-where",
                "order": 1,
                "duration_minutes": 12,
                "summary": "Query rows cleanly using `SELECT`, `DISTINCT`, `WHERE`, `LIKE`, `ORDER BY`, and `LIMIT`.",
                "explanation": (
                    "SQL is declarative: you describe *what* rows and columns you want, and the database engine finds the fastest plan. Remember `NULL` is not equal to `0` or `''` — always test for nullness with `IS NULL` or `IS NOT NULL`."
                ),
                "key_points": [
                    "`WHERE col IS NULL` checks for missing values (`col = NULL` does NOT work in SQL).",
                    "`ORDER BY score DESC LIMIT 5` returns the top 5 rows.",
                    "`LIKE 'VIT%'` matches strings starting with `VIT` (`%` = 0 or more chars).",
                ],
                "code_example": (
                    "SELECT title, category_id\n"
                    "FROM base_resource\n"
                    "WHERE is_featured = 1\n"
                    "ORDER BY created_at DESC\n"
                    "LIMIT 5;"
                ),
                "code_output": "Returns the 5 newest featured resources",
                "questions": [
                    {
                        "question": "Which SQL condition correctly finds rows where `email` is missing (`NULL`)?",
                        "code_snippet": "",
                        "options": [
                            "WHERE email = NULL",
                            "WHERE email == NULL",
                            "WHERE email IS NULL",
                            "WHERE email NOT EXISTS",
                        ],
                        "correct_index": 2,
                        "explanation": "In SQL three-valued logic, `= NULL` yields UNKNOWN; always use `IS NULL` or `IS NOT NULL`.",
                    },
                    {
                        "question": "Which clause removes duplicate values from a `SELECT` result?",
                        "code_snippet": "",
                        "options": ["UNIQUE", "DISTINCT", "FILTER", "SINGLE"],
                        "correct_index": 1,
                        "explanation": "`SELECT DISTINCT column FROM table;` eliminates duplicate rows from the output.",
                    },
                    {
                        "question": "What does `WHERE name LIKE 'A%'` match?",
                        "code_snippet": "",
                        "options": [
                            "Names ending with A",
                            "Names starting with A",
                            "Names of length 2 starting with A",
                            "Names equal to 'A%' literally",
                        ],
                        "correct_index": 1,
                        "explanation": "`%` is a wildcard for zero or more characters, so `'A%'` matches any string beginning with `A`.",
                    },
                    {
                        "question": "How do you sort query results from highest marks to lowest?",
                        "code_snippet": "",
                        "options": [
                            "SORT BY marks TOP",
                            "ORDER BY marks ASC",
                            "ORDER BY marks DESC",
                            "GROUP BY marks DESC",
                        ],
                        "correct_index": 2,
                        "explanation": "`ORDER BY marks DESC` sorts in descending order (highest first).",
                    },
                ],
            },
            {
                "title": "GROUP BY, Aggregates & JOINs",
                "slug": "sql-joins-groupby",
                "order": 2,
                "duration_minutes": 15,
                "summary": "Combine related tables with `INNER JOIN` / `LEFT JOIN` and summarize groups with `COUNT`, `AVG`, and `HAVING`.",
                "explanation": (
                    "Relational databases normalize data across tables (like `base_category` and `base_resource`). Use `INNER JOIN` to return matching rows from both tables, or `LEFT JOIN` to keep all rows from the left table even when there are no matches on the right.\n\n"
                    "Remember: `WHERE` filters individual rows **before** grouping; `HAVING` filters grouped aggregates **after** `GROUP BY`."
                ),
                "key_points": [
                    "`WHERE` filters rows before `GROUP BY`; `HAVING` filters groups after aggregation.",
                    "`LEFT JOIN` keeps all left-table rows (putting `NULL` for missing right-table columns).",
                    "`COUNT(*)` counts all rows in each group, while `COUNT(col)` ignores `NULL` values.",
                ],
                "code_example": (
                    "SELECT c.name, COUNT(r.id) AS total_resources\n"
                    "FROM base_category c\n"
                    "LEFT JOIN base_resource r ON r.category_id = c.id\n"
                    "GROUP BY c.id, c.name\n"
                    "HAVING COUNT(r.id) >= 2;"
                ),
                "code_output": "Lists each category with 2+ resources",
                "questions": [
                    {
                        "question": "What is the key difference between `WHERE` and `HAVING` in SQL?",
                        "code_snippet": "",
                        "options": [
                            "They are identical aliases",
                            "`WHERE` filters individual rows before grouping; `HAVING` filters aggregated groups after `GROUP BY`",
                            "`HAVING` only works with `DELETE`",
                            "`WHERE` can use `COUNT(*)` directly without `GROUP BY`",
                        ],
                        "correct_index": 1,
                        "explanation": "Row-level conditions go in `WHERE`; aggregate conditions like `HAVING COUNT(*) > 3` go in `HAVING`.",
                    },
                    {
                        "question": "Which join keeps ALL rows from `students` even if a student has zero rows in `submissions`?",
                        "code_snippet": "",
                        "options": ["INNER JOIN", "LEFT JOIN", "CROSS JOIN", "SELF JOIN"],
                        "correct_index": 1,
                        "explanation": "`LEFT JOIN` preserves every row from the left table (`students`) and fills unmatched right columns with `NULL`.",
                    },
                    {
                        "question": "What does `COUNT(email)` do compared to `COUNT(*)`?",
                        "code_snippet": "",
                        "options": [
                            "Both always return the exact same number",
                            "`COUNT(email)` skips rows where `email` is NULL, while `COUNT(*)` counts all rows",
                            "`COUNT(email)` counts distinct emails only",
                            "`COUNT(*)` throws an error if any column is NULL",
                        ],
                        "correct_index": 1,
                        "explanation": "`COUNT(column)` counts only non-NULL values in that column, whereas `COUNT(*)` counts total rows.",
                    },
                    {
                        "question": "Which SQL constraint uniquely identifies each row in a table and disallows NULLs?",
                        "code_snippet": "",
                        "options": ["FOREIGN KEY", "DEFAULT", "PRIMARY KEY", "INDEX"],
                        "correct_index": 2,
                        "explanation": "A `PRIMARY KEY` uniquely identifies every record and cannot contain `NULL`.",
                    },
                ],
            },
        ],
    },
]


@transaction.atomic
def ensure_seeded(force=False):
    if (
        not force
        and Category.objects.exists()
        and Resource.objects.exists()
        and ProgrammingLanguage.objects.exists()
        and LanguageTopic.objects.exists()
        and QuizQuestion.objects.exists()
    ):
        return False

    cat_map = {}
    for c in CATEGORIES_DATA:
        obj, _ = Category.objects.update_or_create(
            slug=c["slug"],
            defaults={
                "name": c["name"],
                "domain": c["domain"],
                "description": c["description"],
            },
        )
        cat_map[c["slug"]] = obj

    if force:
        # Remove old DSA-only seeded items when refreshing cleanly
        Resource.objects.filter(
            title__in=[
                "VisuAlgo — Algorithm Animations",
                "NeetCode 150 Roadmap",
                "CP-Algorithms (e-maxx)",
                "Striver's A2Z DSA Sheet",
                "System Design Primer (GitHub)",
                "Refactoring.Guru — Design Patterns",
                "roadmap.sh — Developer Roadmaps",
            ]
        ).delete()

    for r in RESOURCES_DATA:
        cat = cat_map[r["category"]]
        Resource.objects.update_or_create(
            title=r["title"],
            defaults={
                "category": cat,
                "description": r["description"],
                "link": r["link"],
                "is_featured": r["is_featured"],
            },
        )

    for lang_data in LANGUAGES_CURRICULUM:
        lang, _ = ProgrammingLanguage.objects.update_or_create(
            slug=lang_data["slug"],
            defaults={
                "name": lang_data["name"],
                "badge": lang_data["badge"],
                "accent_color": lang_data["accent_color"],
                "difficulty": lang_data["difficulty"],
                "tagline": lang_data["tagline"],
                "order": lang_data["order"],
            },
        )

        kept_topic_slugs = []
        for t_data in lang_data["topics"]:
            t_slug = t_data.get("slug") or slugify(t_data["title"])[:100]
            kept_topic_slugs.append(t_slug)
            topic, _ = LanguageTopic.objects.update_or_create(
                language=lang,
                slug=t_slug,
                defaults={
                    "title": t_data["title"],
                    "order": t_data["order"],
                    "duration_minutes": t_data["duration_minutes"],
                    "summary": t_data["summary"],
                    "explanation": t_data["explanation"],
                    "key_points": t_data["key_points"],
                    "code_example": t_data["code_example"],
                    "code_output": t_data.get("code_output", ""),
                },
            )

            topic.questions.all().delete()
            for q_idx, q_data in enumerate(t_data["questions"], start=1):
                QuizQuestion.objects.create(
                    topic=topic,
                    order=q_idx,
                    question=q_data["question"],
                    code_snippet=q_data.get("code_snippet", ""),
                    options=q_data["options"],
                    correct_index=q_data["correct_index"],
                    explanation=q_data["explanation"],
                )

    return True
