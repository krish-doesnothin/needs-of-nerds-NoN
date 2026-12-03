from courses.content.base import chapter as C, course

COURSE = course(
    "go", "Go", "modern", "Intermediate", "Go", "#00ADD8", 20,
    "Simple, fast and built for concurrent services.",
    "Go was designed at Google for reliable networked software. Small syntax, fast compilation, "
    "goroutines and channels make concurrent servers approachable. This course covers the "
    "language from fmt.Println to interfaces and channels.",
    [
        C(
            "Introduction to Go", "b",
            "Run a Go program; Understand packages and imports; Print with fmt.Println",
            "Go programs are organised into packages, and executable programs use package main with a main function. Imports bring in standard library packages such as fmt. The go tool compiles and runs programs without a separate build step.",
            'package main\n\nimport "fmt"\n\nfunc main() {\n\tfmt.Println("Hello, nerd!")\n\tfmt.Println("Go compiles fast.")\n}',
            "Hello, nerd!\nGo compiles fast.",
            syntax='package main\n\nimport "fmt"\n\nfunc main() {\n\tfmt.Println("text")\n}',
            real="Docker, Kubernetes and many cloud APIs are written in Go because binaries deploy as a single file.",
            mistakes="Adding a semicolon habit from other languages (Go inserts them automatically); Leaving an imported package unused, which is a compile error",
            notes="Run with go run main.go, build with go build.",
            terms="Package: a directory of Go files compiled together; Goroutine: a lightweight thread of execution",
            tasks="""
basic|Hello Go|Print Hello, nerd! with fmt.Println.||Hello, nerd!|fmt|Import fmt.
basic|Two lines|Print your name and language on separate lines.||Ada\nGo|Println|Two calls.
intermediate|Arithmetic output|Print the sum and product of 6 and 7.||13 42|Println|Pass two arguments.
intermediate|Printf format|Print Value: 42 using fmt.Printf and %d.||Value: 42|Printf|Use the right verb.
advanced|Multiple verbs|Print a name and xp with %s and %d in one Printf.||Ada 750|Printf|Order matters.
""",
            quiz="""
Which function marks an executable program?|main;start;init;run|0|Execution begins at main.|Programs
Which package provides Println?|fmt;main;os;strings|0|fmt handles formatted output.|Packages
""",
        ),
        C(
            "Variables, Types and Constants", "b",
            "Declare variables with var and :=; Understand zero values; Convert between types explicitly",
            "Go is statically typed and requires explicit conversions. Inside functions, := declares and assigns in one step. Uninitialised variables get a zero value, such as 0, false or an empty string, which removes undefined-value bugs.",
            'package main\n\nimport "fmt"\n\nfunc main() {\n\tvar name string = "Ada"\n\txp := 750\n\tvar ratio float64 = 0.75\n\tfmt.Println(name, xp, ratio)\n\tfmt.Printf("%T %T\\n", xp, ratio)\n}',
            "Ada 750 0.75\nint float64",
            syntax='var name string = "Ada"\nxp := 750\nconst Pi = 3.14159\ntotal := float64(xp) * 1.5',
            real="A metrics service uses int64 counters and float64 for latency averages.",
            mistakes="Trying to assign an int to a float64 variable without conversion; Declaring a variable and never using it",
            notes="Unused variables are compile errors in Go, which keeps code clean.",
            terms="Zero value: the default value of an uninitialised type; Type conversion: explicitly changing a value's type",
            tasks="""
basic|Declare and print|Declare a string and an int and print both.||Ada 750|var, :=|Use := inside main.
basic|Zero values|Declare variables without values and print them.||0 false|zero values|Print a string, int and bool.
intermediate|Convert a number|Convert an int to float64, multiply by 1.5 and print it.||15|conversion|float64(x).
intermediate|Constant|Declare a constant for the pass mark and print it with a score.||60|constants|Use const.
advanced|Type inspection|Print the types of an int, float64, string and bool with %T.||int float64 string bool|Printf|One Printf call.
""",
            quiz="""
Which declares and assigns inside a function?|:=;var;let;const|0|Short declaration infers the type.|Declarations
What is the zero value of a bool?|false;true;0;nil|0|Booleans default to false.|Zero values
""",
        ),
        C(
            "Control Flow and Functions", "b",
            "Write if and switch statements; Use the single for loop; Return multiple values from functions",
            "Go has if, switch and one loop keyword: for. The for loop can act as while by omitting the condition. Functions can return several values, which is how Go reports a result and an error together.",
            'package main\n\nimport "fmt"\n\nfunc divmod(a, b int) (int, int) {\n\treturn a / b, a % b\n}\n\nfunc main() {\n\tq, r := divmod(17, 5)\n\tfmt.Println(q, r)\n\ttotal := 0\n\tfor i := 1; i <= 5; i++ {\n\t\ttotal += i\n\t}\n\tfmt.Println(total)\n}',
            "3 2\n15",
            syntax='if x > 0 { } else { }\nfor i := 0; i < n; i++ { }\nfor x < 10 { }\nfunc f(a int) (int, error) { }',
            real="Every Go function that reads a file or parses input returns a value plus an error.",
            mistakes="Adding parentheses around the if condition, which Go rejects; Ignoring the error return value",
            notes="switch cases do not fall through unless you write fallthrough explicitly.",
            terms="Multiple return values: a function result tuple; Error value: a returned value describing failure",
            tasks="""
basic|Even or odd|Read an int and print even or odd.||8|even|if, %|No surrounding parentheses.
basic|Sum to N|Print 1 + ... + n using a for loop.|5|15|for|Standard three-clause loop.
intermediate|Two-value function|Write divmod returning quotient and remainder, then print both.||3 2|multiple returns|Return two values.
intermediate|FizzBuzz|Print numbers 1-15, replacing multiples of 3 with Fizz, 5 with Buzz and both with FizzBuzz.||1 2 Fizz 4 Buzz|switch, if|Check both divisibility first.
advanced|Prime check|Write isPrime(n int) bool and print the result for 13.||true|functions, for|Test divisors up to sqrt.
""",
            quiz="""
How many loop keywords does Go have?|One (for);Two (for, while);Three;None|0|for covers every loop form.|Loops
How does Go report failures?|By returning an error value;By throwing exceptions;By crashing;By logging only|0|Errors are ordinary values.|Errors
""",
        ),
        C(
            "Structs, Slices and Maps", "i",
            "Define structs with methods; Work with slices; Use maps for key lookups",
            "A struct groups fields, and methods attach behaviour to a type. Slices are growable views over arrays, created with append. Maps store key-value pairs and return a second bool when looking up a key, which distinguishes a missing key from a zero value.",
            'package main\n\nimport "fmt"\n\ntype Student struct {\n\tName string\n\tXP   int\n}\n\nfunc main() {\n\ts := Student{Name: "Ada", XP: 750}\n\tscores := []int{72, 91}\n\tscores = append(scores, 65)\n\txp := map[string]int{"Ada": 750}\n\tvalue, ok := xp["Ada"]\n\tfmt.Println(s.Name, s.XP, len(scores), value, ok)\n}',
            "Ada 750 3 750 true",
            syntax='type T struct { Field int }\nitems := []int{1, 2}\nitems = append(items, 3)\nm := map[string]int{}\nv, ok := m["key"]\nfor i, item := range items { }',
            real="A JSON API decodes requests into structs and returns slices of them as lists.",
            mistakes="Copying a slice header and expecting independent data; Writing to a nil map, which panics",
            notes="Maps are unordered; sort keys if output order matters.",
            terms="Slice: a growable view over an array; Struct tag: metadata used by encoders such as encoding/json",
            tasks="""
basic|Define a struct|Define Student with Name and XP and print an instance.||Ada 750|struct|Use field names in the literal.
basic|Append to slice|Create a slice of three ints with append and print the length.||3|slices|append returns a new slice.
intermediate|Slice sum|Print the sum of a slice of five numbers.||15|range|Loop with for range.
intermediate|Map lookup|Store two students in a map and print one value with the ok check.||750 true|maps|value, ok := m[key].
advanced|Sort structs|Sort a slice of Student by XP descending using sort.Slice.||highest first|sort|Return scores[i] > scores[j].
""",
            quiz="""
What does append return?|A new slice;Nothing;An index;An error|0|Assign the result back.|Slices
What does the second map return value mean?|Whether the key exists;The value type;The map length;An error|0|ok is true when the key is present.|Maps
""",
        ),
        C(
            "Interfaces, Errors and Goroutines", "a",
            "Satisfy interfaces implicitly; Wrap and return errors; Run concurrent work with goroutines and channels",
            "An interface lists methods, and any type with those methods satisfies it automatically. Errors are values, usually created with errors.New or fmt.Errorf and checked with errors.Is. Goroutines run functions concurrently, and channels pass values between them safely.",
            'package main\n\nimport (\n\t"errors"\n\t"fmt"\n\t"sync"\n)\n\ntype Speaker interface { Speak() string }\ntype Nerd struct{}\n\nfunc (Nerd) Speak() string { return "hello" }\n\nfunc load(ok bool) (string, error) {\n\tif !ok {\n\t\treturn "", errors.New("not found")\n\t}\n\treturn "loaded", nil\n}\n\nfunc main() {\n\tvar s Speaker = Nerd{}\n\tresult, err := load(true)\n\tvar wg sync.WaitGroup\n\twg.Add(1)\n\tgo func() { defer wg.Done(); fmt.Println("worker done") }()\n\twg.Wait()\n\tfmt.Println(s.Speak(), result, err)\n}',
            "worker done\nhello loaded <nil>",
            syntax='type I interface { Method() string }\nif err != nil { return err }\nwg.Add(1)\ngo func() { defer wg.Done() }()\nch := make(chan int)\nch <- 1',
            real="An HTTP server handles each request in its own goroutine, sharing state through channels instead of locks.",
            mistakes="Starting goroutines without waiting, so main exits first; Sending on an unbuffered channel with no receiver and deadlocking",
            notes="Use sync.WaitGroup to wait for a group of goroutines, or errgroup for error propagation.",
            terms="Interface satisfaction: implementing methods without declaring it; Channel: a typed pipe for communication between goroutines",
            tasks="""
basic|Implement an interface|Define Speaker and a type that satisfies it, then call the method through the interface.||hello|interface|Method signature must match exactly.
basic|Return an error|Write a function returning an error when input is empty and print it.||not found|errors.New|Return nil on success.
intermediate|Wrap an error|Wrap an error with fmt.Errorf and %w, then check it with errors.Is.||true|%w, errors.Is|Return the wrapped error.
intermediate|Wait for goroutines|Start two goroutines that print and wait with a WaitGroup.||two lines|sync.WaitGroup|Add before starting, Done at the end.
advanced|Channel sum|Send three numbers through a channel and print their sum.||6|channels|Close the channel and range over it.
""",
            quiz="""
How does a type satisfy a Go interface?|By implementing its methods;By declaring implements;By embedding the interface;By registering it|0|Satisfaction is implicit.|Interfaces
What is a channel for?|Passing values between goroutines;Storing files;Formatting output;Logging|0|Channels synchronise communication.|Concurrency
""",
        ),
    ],
)
