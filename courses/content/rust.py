from courses.content.base import chapter as C, course

COURSE = course(
    "rust", "Rust", "modern", "Advanced", "Rs", "#DEA584", 26,
    "Memory safety without a garbage collector.",
    "Rust prevents whole classes of bugs at compile time: no null dereferences, no data races and "
    "no use-after-free. The ownership rules feel strict at first and then become a design tool. "
    "This course covers ownership, borrowing, enums, pattern matching and error handling.",
    [
        C(
            "Introduction to Rust", "b",
            "Create a Cargo project; Write a main function; Print with println!",
            "Rust is a compiled systems language with a strong type system and no garbage collector. Cargo manages projects, builds and dependencies. println! is a macro that formats output, and the exclamation mark distinguishes macros from functions.",
            'fn main() {\n    println!("Hello, nerd!");\n    println!("Rust checks at compile time.");\n}',
            "Hello, nerd!\nRust checks at compile time.",
            syntax='fn main() {\n    println!("text");\n}\n\ncargo new project\ncargo run',
            real="Firefox components, the Linux kernel and many CLI tools now use Rust for safety-critical code.",
            mistakes="Writing println without the ! and calling a macro as a function; Forgetting the semicolon after a statement",
            notes="Create a project with cargo new hello, then run cargo run.",
            terms="Cargo: Rust's build tool and package manager; Macro: code that expands at compile time, marked with !",
            tasks="""
basic|Hello Rust|Print Hello, nerd! with println!.||Hello, nerd!|println!|Include the exclamation mark.
basic|Two lines|Print your name and language on separate lines.||Ada\nRust|println!|Two macro calls.
intermediate|Format values|Print the sum of 6 and 7 using {} placeholders.||13|println!|Commas separate arguments.
intermediate|Named placeholders|Print Name: Ada using a captured variable in the format string.||Name: Ada|println!, capture|Use {name} with a variable name.
advanced|Debug output|Print a tuple with {:?} debug formatting.||(1, "a")|{:?}|Derive Debug where needed.
""",
            quiz="""
Which command builds and runs a Cargo project?|cargo run;cargo build only;rustc run;cargo start|0|It compiles and executes.|Cargo
What does the ! in println! indicate?|A macro;A function;A type;A comment|0|Macros are called with !.|Macros
""",
        ),
        C(
            "Variables, Types and Ownership Basics", "b",
            "Declare immutable and mutable variables; Use scalar and string types; See ownership move a String",
            "Bindings are immutable by default and marked mut when they must change. Rust has integers, floats, booleans, chars and two string types: String owns heap data, while &str is a borrowed view. Assigning a String moves ownership, so the old binding cannot be used.",
            'fn main() {\n    let name = "Ada";\n    let mut xp = 750;\n    xp += 50;\n    let owned = String::from("Needs Of Nerds");\n    let borrowed = &owned;\n    println!("{name} {xp} {borrowed}");\n}',
            "Ada 800 Needs Of Nerds",
            syntax='let x = 5;\nlet mut y = 10;\ny += 1;\nlet s = String::from("text");\nlet slice = &s[0..2];',
            real="A parser returns &str slices into the original input instead of copying strings.",
            mistakes="Forgetting mut and getting a compile error on reassignment; Using a String after it was moved",
            notes="Shadowing with let creates a new binding and can change the type.",
            terms="Ownership: the rule that each value has one owner; Borrowing: using a reference without taking ownership",
            tasks="""
basic|Immutable binding|Declare an immutable value and print it.||5|let|No mut needed.
basic|Mutable counter|Declare a mutable int, add 3 and print it.||8|mut|Reassign with +=.
intermediate|Owned string|Create a String from a literal, print its length and its content.||14|String, len|String::from.
intermediate|Shadowing|Shadow a variable with a new type and print both values.||5 five|shadowing|Two let bindings.
advanced|Borrow not move|Borrow a String with & and print it twice without moving.||twice printed|borrowing|Pass &value to println!.
""",
            quiz="""
Are Rust bindings immutable by default?|Yes;No;Only in functions;Only for numbers|0|Add mut to allow mutation.|Variables
What does String::from create?|An owned heap string;A borrowed slice;A char;A tuple|0|It allocates owned text.|Strings
""",
        ),
        C(
            "Control Flow and Functions", "b",
            "Write if expressions and loops; Define functions with typed parameters; Return values from blocks",
            "Rust's if is an expression, so it can produce a value. Loops come as loop, while and for, and for iterates ranges or collections. Function parameters and return types must be declared, and the last expression without a semicolon is the return value.",
            'fn square(n: i32) -> i32 {\n    n * n\n}\n\nfn main() {\n    let total: i32 = (1..=5).map(square).sum();\n    let label = if total > 50 { "big" } else { "small" };\n    for n in 1..=3 {\n        println!("{n}");\n    }\n    println!("{total} {label}");\n}',
            "1\n2\n3\n55 big",
            syntax='if cond { a } else { b }\nloop { break }\nwhile cond { }\nfor n in 1..=5 { }\nfn f(a: i32) -> i32 { a + 1 }',
            real="A CLI reads arguments, loops over files and returns an exit code from main.",
            mistakes="Adding a semicolon to the last expression and turning it into () ; Forgetting that ranges are exclusive unless you use ..=",
            notes="if branches must all produce the same type when used as an expression.",
            terms="Expression: code that produces a value; Exclusive range: a..b does not include b",
            tasks="""
basic|Even or odd|Return even or odd for an int.||even|if expression|Both branches return &str.
basic|Sum a range|Print the sum of 1..=10.||55|for, sum|Use .sum().
intermediate|Square function|Write fn square(n: i32) -> i32 and print square(6).||36|functions|No semicolon on the last expression.
intermediate|FizzBuzz|Print 1-15 with Fizz, Buzz and FizzBuzz replacements.||1 2 Fizz 4 Buzz|if, %, for|Check both divisors first.
advanced|Prime check|Write is_prime(n: u32) -> bool and print it for 13.||true|functions, loops|Return early on a divisor.
""",
            quiz="""
What is the return value of a block?|Its last expression;Its first statement;Always () ;The function name|0|Omit the semicolon to return.|Expressions
Is 1..=5 inclusive?|Yes;No;Only in for loops;Only for integers|0|The equals makes it inclusive.|Ranges
""",
        ),
        C(
            "Structs, Enums and Pattern Matching", "i",
            "Define structs with methods; Model alternatives with enums; Handle Option with match",
            "Structs group named fields, and impl blocks add methods. Enums express a value that is one of several variants, each able to carry data. match must handle every variant, and Option<T> replaces null by making absence explicit.",
            '#[derive(Debug)]\nstruct Student {\n    name: String,\n    xp: u32,\n}\n\nimpl Student {\n    fn level(&self) -> &str {\n        if self.xp >= 150 { "Explorer" } else { "Beginner" }\n    }\n}\n\nenum Status {\n    Active,\n    Paused(String),\n}\n\nfn main() {\n    let ada = Student { name: String::from("Ada"), xp: 750 };\n    let found: Option<u32> = Some(ada.xp);\n    let label = match found {\n        Some(xp) if xp > 500 => "veteran",\n        Some(_) => "learning",\n        None => "unknown",\n    };\n    println!("{} {} {}", ada.name, ada.level(), label);\n}',
            "Ada Explorer veteran",
            syntax='struct T { field: u32 }\nimpl T { fn m(&self) -> u32 { self.field } }\nenum E { A, B(u32) }\nmatch value { Some(x) => x, None => 0 }',
            real="A parser represents every token as an enum variant and exhaustively matches each one.",
            mistakes="Forgetting to derive Debug and then failing to print a struct; Non-exhaustive match, which is a compile error",
            notes="Use if let when you only care about one variant.",
            terms="Enum: a type with a fixed set of variants; Exhaustive match: handling every possible variant",
            tasks="""
basic|Define a struct|Create a Student struct and print its fields.||Ada 750|struct|Use {:?} or individual fields.
basic|Method|Add a level() method returning Beginner below 150 XP.||Beginner|impl|Take &self.
intermediate|Option match|Match on an Option<u32> and print found or missing.||found|match|Handle Some and None.
intermediate|Enum with data|Create an enum with a variant carrying a String and print it with match.||paused: maintenance|enums, match|Bind the inner value.
advanced|Derive and compare|Derive PartialEq on a struct and compare two instances.||true|derive|Both fields must be equal.
""",
            quiz="""
What does Option<T> replace?|Null;Errors;Lifetimes;Traits|0|Absence is explicit.|Option
Must a match be exhaustive?|Yes;No;Only for enums;Only for integers|0|The compiler requires every case.|Matching
""",
        ),
        C(
            "Ownership, Borrowing and Results", "a",
            "Pass ownership and borrow explicitly; Use &mut for controlled mutation; Propagate errors with Result and ?",
            "Ownership moves on assignment or when passing by value, and borrowing lets a function read or write without taking ownership. Result<T, E> makes failure explicit, and the ? operator returns early on error. These rules eliminate data races and use-after-free at compile time.",
            'fn longest(a: &str, b: &str) -> &str {\n    if a.len() >= b.len() { a } else { b }\n}\n\nfn parse_score(text: &str) -> Result<u8, String> {\n    let score: u8 = text.trim().parse().map_err(|_| "invalid score".to_string())?;\n    if score > 100 {\n        return Err("score too high".to_string());\n    }\n    Ok(score)\n}\n\nfn main() {\n    println!("{}", longest("python", "sql"));\n    match parse_score("95") {\n        Ok(score) => println!("score {score}"),\n        Err(message) => println!("error: {message}"),\n    }\n}',
            "python\nscore 95",
            syntax='fn f(x: &String) { }\nfn g(x: &mut Vec<i32>) { x.push(1); }\nfn h() -> Result<u8, String> { Ok(1) }\nlet n = h()?;',
            real="Every fallible file or network operation in Rust returns Result, and ? keeps handlers short.",
            mistakes="Borrowing a value mutably twice at the same time; Using ? in a function whose return type is not Result",
            notes="Immutable borrows can coexist; a mutable borrow must be exclusive.",
            terms="Mutable reference: &mut, an exclusive borrow that can write; ? operator: returns early when the result is Err",
            tasks="""
basic|Borrow a string|Write a function taking &str, returning its length and printing it.||3|borrowing|Do not take ownership.
basic|Mutable vector|Write a function taking &mut Vec<i32> that pushes a value, then print the vector.||[1]|&mut|Declare the vector mut.
intermediate|Longest of two|Return the longer of two &str slices and print it.||python|lifetimes elided|Return one of the inputs.
intermediate|Result parsing|Parse a string to u8, returning an error message on failure.||42|Result|Use map_err.
advanced|Propagate with ?|Write a function using ? to return early on invalid input and print both success and failure cases.||error: invalid|? operator|Return Result from main helper.
""",
            quiz="""
How many mutable borrows may exist at once?|One;Two;Unlimited;None|0|Mutable access must be exclusive.|Borrowing
What does ? do in a function returning Result?|Returns early on Err;Panics;Ignores the error;Retries|0|It propagates the error.|Errors
""",
        ),
    ],
)
