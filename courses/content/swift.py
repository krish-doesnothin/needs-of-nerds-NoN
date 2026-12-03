from courses.content.base import chapter as C, course

COURSE = course(
    "swift", "Swift", "modern", "Intermediate", "Sw", "#FA7343", 20,
    "Build fast, safe apps for Apple platforms.",
    "Swift is Apple's language for iOS, macOS and beyond. It combines strong typing, optionals and "
    "value types with modern concurrency. This course covers the syntax, collections, protocols "
    "and async work you need to read and write real Swift.",
    [
        C(
            "Introduction to Swift", "b",
            "Write a first Swift program; Use let and var; Interpolate strings",
            "Swift is a compiled, type-safe language developed by Apple. let creates a constant and var a variable, and string interpolation uses \\(expression). Swift can run in a playground for instant feedback or be compiled into an app.",
            'let name = "Ada"\nvar xp = 750\nxp += 50\nprint("Hello, \\(name)")\nprint("XP: \\(xp)")',
            "Hello, Ada\nXP: 800",
            syntax='let constant = "value"\nvar variable = 0\nprint("text \\(variable)")',
            real="Every iPhone app, from banking to games, is built with Swift or Objective-C.",
            mistakes="Using var when a value never changes; Forgetting the parentheses in string interpolation",
            notes="Swift Playgrounds or Xcode both run Swift; swiftc compiles from the terminal.",
            terms="Constant: a value that cannot change, declared with let; Interpolation: inserting values into a string with \\()",
            tasks="""
basic|Hello Swift|Print Hello, nerd! with print.||Hello, nerd!|print|No semicolon needed.
basic|Two lines|Print your name and language on two lines.||Ada\nSwift|print|Two calls.
intermediate|Mutable counter|Start with var xp = 750, add 50 and print it.||800|var|Reassign with +=.
intermediate|Interpolation|Print Ada has 750 XP using string interpolation.||Ada has 750 XP|interpolation|Use \\(variable).
advanced|Type inference|Declare one Int, one Double and one String without annotations and print their types.||types shown|inference|Swift infers from the value.
""",
            quiz="""
Which keyword declares a constant?|let;var;const;final|0|let values cannot change.|Declarations
How do you interpolate a value in Swift?|\\(value);{value};$value;%value|0|Backslash-parentheses inserts expressions.|Strings
""",
        ),
        C(
            "Types and Optionals", "b",
            "Use Int, Double, Bool and String; Handle optionals with if let and guard; Provide default values",
            "Swift is strongly typed and has no implicit conversions between numeric types. An optional represents a value that may be absent, written T?. You unwrap it with if let, guard let or the nil-coalescing operator ??, which keeps absence explicit.",
            'func greet(name: String?) -> String {\n    guard let name = name else {\n        return "Hello, guest"\n    }\n    return "Hello, \\(name)"\n}\n\nlet age: Int? = 25\nlet shown = age ?? 0\nprint(greet(name: nil))\nprint(greet(name: "Ada"))\nprint(shown)\n',
            "Hello, guest\nHello, Ada\n25",
            syntax='var name: String? = nil\nif let name = name { }\nguard let value = optional else { return }\nlet safe = optional ?? 0\nlet n = Int("42")',
            real="A settings screen treats a missing saved username as an optional and shows a guest label.",
            mistakes="Force unwrapping with ! and crashing; Assuming Int(\"abc\") returns a number instead of nil",
            notes="guard requires an early exit in the else branch.",
            terms="Optional: a type that may contain a value or nil; Unwrapping: safely extracting the value",
            tasks="""
basic|Optional fallback|Declare an optional Int and print it with ??.||0|??|Provide a default.
basic|if let|Unwrap an optional String with if let and print it.||Ada|if let|Shadow the name.
intermediate|guard unwrap|Write a function using guard let and returning a message for nil.||Hello, guest|guard|Early return.
intermediate|String to Int|Convert "42" to Int and print the result, handling nil.||42|Int()|Use if let.
advanced|Conversion safety|Convert three strings to Int and print only valid ones using compactMap.||[1, 2]|compactMap|Invalid values become nil and drop out.
""",
            quiz="""
What does String? represent?|An optional string;A required string;An array;A function|0|The question mark allows nil.|Optionals
What does guard require?|An early exit in else;A return value;A loop;A comment|0|The else branch must not continue.|Guard
""",
        ),
        C(
            "Collections and Control Flow", "b",
            "Use Array and Dictionary; Loop with for-in; Write switch statements with ranges",
            "Swift arrays keep ordered values and dictionaries map keys to values. for-in iterates collections and ranges, and switch supports pattern matching with ranges and multiple cases, and must be exhaustive.",
            'let scores = [72, 91, 65]\nvar roster = ["Ada": 750, "Grace": 900]\nroster["Ada"] = 800\n\nfor score in scores where score >= 70 {\n    print("pass \\(score)")\n}\n\nlet band: String\nswitch scores.max() ?? 0 {\ncase 90...: band = "A"\ncase 70..<90: band = "B"\ndefault: band = "C"\n}\nprint(band, roster["Ada"] ?? 0)\n',
            "pass 72\npass 91\nA 800",
            syntax='let items = [1, 2, 3]\nvar map = ["key": 1]\nfor item in items { }\nfor (key, value) in map { }\nswitch value { case 1...5: ... default: ... }',
            real="A feed app stores posts in an array and user profiles in a dictionary by id.",
            mistakes="Forgetting switch must cover every case; Mutating a dictionary while iterating it",
            notes="Dictionaries are unordered; sort keys before displaying them.",
            terms="Array: an ordered collection; Dictionary: an unordered key-value collection",
            tasks="""
basic|Array count|Create an array of three numbers and print its count.||3|Array|Use .count.
basic|Dictionary lookup|Create a dictionary with two entries and print one value.||750|Dictionary|Subscript returns an optional.
intermediate|Filter loop|Print only scores of 70 or more from an array.||72 91|for, where|Use a where clause.
intermediate|Sum array|Print the sum of an array of numbers.||316|reduce|reduce(0, +).
advanced|Switch ranges|Map a score to a grade with a range switch and print it.||B|switch|Use 70..<90.
""",
            quiz="""
Which collection maps keys to values?|Dictionary;Array;Set;Tuple|0|Dictionaries store key-value pairs.|Collections
Does a switch need a default case?|Only if it is not exhaustive;Never;Always;Only for strings|0|All possibilities must be handled.|Switch
""",
        ),
        C(
            "Structs, Classes and Protocols", "i",
            "Choose between structs and classes; Use protocols for shared behaviour; Add extensions",
            "Structs are value types copied on assignment, while classes are reference types shared between owners. Protocols declare requirements that structs and classes can adopt, and extensions add methods to any type, including ones you do not own.",
            'protocol Describable {\n    var summary: String { get }\n}\n\nstruct Student: Describable {\n    let name: String\n    var xp: Int\n    var summary: String { "\\(name): \\(xp) XP" }\n}\n\nclass Course {\n    var title: String\n    init(title: String) { self.title = title }\n}\n\nextension Student {\n    func addXp(_ amount: Int) -> Student {\n        Student(name: name, xp: xp + amount)\n    }\n}\n\nlet ada = Student(name: "Ada", xp: 750)\nprint(ada.summary)\nprint(Course(title: "Swift").title)\n',
            "Ada: 750 XP\nSwift",
            syntax='protocol P { var value: Int { get } }\nstruct S: P { var value: Int }\nclass C { var name: String; init(name: String) { self.name = name } }\nextension S { func extra() { } }',
            real="SwiftUI views are structs, while shared reference data such as a session lives in a class.",
            mistakes="Using a class where copy semantics are safer; Forgetting that structs need initialisers for all stored properties",
            notes="Default to structs; choose classes when identity or shared mutation matters.",
            terms="Value type: copied on assignment, like a struct; Protocol: a contract of properties and methods",
            tasks="""
basic|Struct with property|Define a struct Point with x and y and print an instance.||(1, 2)|struct|Memberwise init is automatic.
basic|Protocol conformance|Define a protocol with a name property and adopt it in a struct.||Ada|protocol|Provide the property.
intermediate|Class init|Create a class with an init and print a property.||Swift|class|Set stored properties in init.
intermediate|Extension method|Add an extension method to String that returns its uppercase form.||HELLO|extension|Return a new value.
advanced|Immutable update|Add addXp returning a new Student and print both old and new xp.||750 800|struct, value semantics|Do not mutate the original.
""",
            quiz="""
Which type is copied on assignment?|Struct;Class;Protocol;Extension|0|Structs are value types.|Types
What does a protocol declare?|Required properties and methods;An implementation;A class hierarchy;A module|0|Conforming types provide the details.|Protocols
""",
        ),
        C(
            "Closures and Error Handling", "a",
            "Use closures for callbacks; Throw and catch errors; Run async work with await",
            "Closures are self-contained blocks of code you can pass around, often used for callbacks and sorting. Functions can be marked throws and errors are handled with do/catch and try. Swift concurrency adds async/await and Task for structured asynchronous work.",
            'enum ScoreError: Error {\n    case outOfRange\n}\n\nfunc validate(_ score: Int) throws -> String {\n    guard (0...100).contains(score) else {\n        throw ScoreError.outOfRange\n    }\n    return "valid \\(score)"\n}\n\nlet scores = [72, 91, 65]\nlet sorted = scores.sorted { $0 > $1 }\nprint(sorted)\n\ndo {\n    print(try validate(95))\n    print(try validate(120))\n} catch {\n    print("error: \\(error)")\n}\n\nfunc load() async -> Int {\n    try? await Task.sleep(nanoseconds: 1_000_000)\n    return 42\n}\n\nTask {\n    print(await load())\n}',
            "[91, 72, 65]\nvalid 95\nerror: outOfRange\n42",
            syntax='func f(_ n: Int) throws -> Int { }\ndo { try f(1) } catch { }\nlet sorted = items.sorted { $0 < $1 }\nfunc load() async -> Int { }\nlet value = await load()',
            real="Network calls are async and throwing, so views handle loading, success and failure states.",
            mistakes="Ignoring a thrown error with try? and losing the reason; Blocking the main thread instead of using async/await",
            notes="Errors conform to the Error protocol; enums are a natural fit for modelling them.",
            terms="Closure: a block of code passed as a value; Throwing function: a function that can propagate an error",
            tasks="""
basic|Sorting closure|Sort [72, 91, 65] descending with a closure.||[91, 72, 65]|closure|$0 > $1.
basic|Throw error|Write a throwing function that rejects negative numbers and catch the error.||error caught|throws, do/catch|Use guard and throw.
intermediate|Map closure|Map [1, 2, 3] to squares with a closure.||[1, 4, 9]|map|$0 * $0.
intermediate|Custom error|Define an enum conforming to Error and throw a specific case.||outOfRange|Error enum|Switch on it in catch.
advanced|Async value|Write an async function returning 42 and print it inside a Task.||42|async/await|Use await.
""",
            quiz="""
How do you call a throwing function?|With try;With throw;With catch;With async|0|try marks the call site.|Errors
What marks an asynchronous function?|async;await;suspend;yield|0|async enables await inside.|Concurrency
""",
        ),
    ],
    comment="// ",
)
