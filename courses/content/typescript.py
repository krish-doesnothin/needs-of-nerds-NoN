from courses.content.base import chapter as C, course

COURSE = course(
    "typescript", "TypeScript", "web", "Intermediate", "TS", "#3178C6", 18,
    "JavaScript with types that catch mistakes early.",
    "TypeScript adds a static type system on top of JavaScript and compiles down to plain JS. "
    "Types document intent, enable safe refactoring and catch whole classes of bugs before the "
    "code ever runs. This course covers annotations, interfaces, generics and narrowing.",
    [
        C(
            "Introduction to TypeScript", "b",
            "Compile TypeScript with tsc; Annotate variables; See type errors before runtime",
            "TypeScript is a superset of JavaScript: every valid JS program is valid TS, but you can add type annotations. The compiler checks types and emits plain JavaScript. Installing TypeScript with npm and running tsc is the standard workflow.",
            'function greet(name: string): string {\n  return `Hello, ${name}!`;\n}\n\nconst xp: number = 750;\nconst topics: string[] = ["types", "generics"];\n\nconsole.log(greet("Ada"), xp, topics.length);',
            "Hello, Ada! 750 2",
            syntax='let name: string = "Ada";\nlet xp: number = 750;\nfunction f(a: number): string { return "x"; }\ntsc file.ts',
            real="Large front-end codebases use TypeScript so a change in one file surfaces breakages everywhere.",
            mistakes="Annotating everything redundantly instead of letting inference work; Compiling with strict mode off and missing null errors",
            notes="Enable strict in tsconfig.json — it catches most beginner mistakes.",
            terms="Annotation: a written type such as : string; Inference: the compiler deducing a type from the value",
            tasks="""
basic|Typed variable|Declare a string and a number with annotations and log them.||Ada 750|annotations|Use const and explicit types.
basic|Typed function|Write a function that takes a string and returns a string.||Hello|function types|Annotate the return type.
intermediate|Typed array|Declare a number array and log its length.||3|arrays|Use number[] or Array<number>.
intermediate|Spot the error|Write a line assigning a string to a number variable and note the compiler error in a comment.||Type error|type checking|Explain the message.
advanced|Interface first|Declare an interface Student with name and xp, then create an object of that type.||Ada 750|interface|Required fields only.
""",
            quiz="""
What does TypeScript compile to?|JavaScript;WebAssembly;Bytecode;C++|0|tsc emits JavaScript.|Compilation
Which flag catches most null errors?|strict;fast;noEmit;target|0|strict enables strictNullChecks and more.|Config
""",
        ),
        C(
            "Types, Interfaces and Unions", "b",
            "Model data with interfaces and type aliases; Use union types; Narrow with typeof and in",
            "Interfaces and type aliases describe the shape of data. Union types allow more than one type, such as string | null, and narrowing uses runtime checks to prove which branch you are in. This is how TypeScript stays safe while remaining flexible.",
            'type Level = "beginner" | "intermediate" | "advanced";\n\ninterface Student {\n  name: string;\n  xp: number;\n  level?: Level;\n}\n\nfunction describe(student: Student): string {\n  const level = student.level ?? "beginner";\n  return `${student.name} (${level}) has ${student.xp} XP`;\n}\n\nconsole.log(describe({ name: "Ada", xp: 750 }));',
            "Ada (beginner) has 750 XP",
            syntax='interface X { name: string; xp?: number; }\ntype ID = string | number;\nfunction f(v: string | number) {\n  if (typeof v === "string") { ... }\n}\nconst level = value ?? "default";',
            real="An API response type is a union of success and error shapes, and narrowing handles each safely.",
            mistakes="Assigning null to a non-nullable field under strict mode; Using any and losing every type guarantee",
            notes="Prefer unknown over any when the type is genuinely not known yet.",
            terms="Union type: a value that may be one of several types; Narrowing: proving a specific type with a runtime check",
            tasks="""
basic|Interface|Define a Student interface with name and xp, then create one object.||Ada 750|interface|Annotate the variable.
basic|Optional field|Add an optional level field and log a fallback when it is missing.||beginner|optional, ??|Use the nullish operator.
intermediate|Union type|Create a type ID = string | number and a function that logs the value.||42|union|Accept both types.
intermediate|Narrowing|Write a function that uppercases only when the value is a string.||ADA|typeof|Check with typeof.
advanced|Discriminated union|Model success and error responses with a status field and narrow with a switch.||handled both|union, switch|Use literal types.
""",
            quiz="""
What does the ? in level?: mean?|The property is optional;It is nullable;It is read-only;It is private|0|Optional properties may be omitted.|Interfaces
Why prefer unknown to any?|It forces a type check before use;It is faster;It allows any operation;It compiles to JS|0|unknown is safe until narrowed.|Types
""",
        ),
        C(
            "Functions and Generics", "i",
            "Type parameters and return values; Write generic functions; Use constraints and overloads",
            "Generics let a function or type work with many types while preserving the relationship between input and output. A type parameter T is inferred from arguments, and extends constrains what T may be. Overloads describe several call signatures for one implementation.",
            'function first<T>(items: T[]): T | undefined {\n  return items[0];\n}\n\nfunction pluck<T, K extends keyof T>(item: T, key: K): T[K] {\n  return item[key];\n}\n\nconst student = { name: "Ada", xp: 750 };\nconsole.log(first([10, 20]), pluck(student, "xp"));\nconsole.log(first<string>(["a", "b"]));',
            "10 750\na",
            syntax='function identity<T>(value: T): T { return value; }\nfunction get<T, K extends keyof T>(obj: T, key: K): T[K] {\n  return obj[key];\n}',
            real="A typed API client returns the exact response type you request, so editors autocomplete fields.",
            mistakes="Adding generics where a simple union would be clearer; Forgetting that T is only a compile-time concept",
            notes="Type parameters vanish at runtime; they cost nothing in the output.",
            terms="Generic: code parameterised by a type; Type constraint: a limit on what a type parameter may be",
            tasks="""
basic|Identity function|Write identity<T>(value: T): T and call it with a number and a string.||42 hello|generics|Use one type parameter.
basic|Generic first|Write first<T>(items: T[]) returning the first item.||10|generics|Return T | undefined.
intermediate|Pair type|Write a function returning a tuple [T, U] for two inputs.||[1, "a"]|generics, tuples|Return a typed tuple.
intermediate|Constrained key|Write pluck<T, K extends keyof T> and use it on an object.||750|keyof|Return T[K].
advanced|Generic repository|Create a class Store<T> with add(item: T) and all(): T[].||2 items|generic class|Keep an internal array.
""",
            quiz="""
What is T in function f<T>(x: T)?|A type parameter;A variable;A runtime value;A module|0|T stands for a type chosen at call time.|Generics
What does keyof T produce?|A union of property names;The values of T;A string;An array|0|It lists keys as literal types.|Utility types
""",
        ),
        C(
            "Classes and Object Types", "i",
            "Implement interfaces with classes; Use access modifiers and readonly; Prefer composition over deep inheritance",
            "TypeScript classes support public, private, protected and readonly members, and a class can declare that it implements an interface. Parameter properties shorten constructors. Interfaces describe capability, which keeps implementations swappable.",
            'interface Named {\n  name: string;\n}\n\nclass Student implements Named {\n  constructor(\n    public readonly name: string,\n    private xp: number = 0\n  ) {}\n\n  addXp(amount: number): this {\n    this.xp += amount;\n    return this;\n  }\n\n  get total(): number {\n    return this.xp;\n  }\n}\n\nconst ada = new Student("Ada").addXp(50);\nconsole.log(ada.name, ada.total);',
            "Ada 50",
            syntax='class X implements Y {\n  constructor(public readonly name: string) {}\n  private value = 0;\n  get total(): number { return this.value; }\n}',
            real="A service class implements a repository interface so tests can swap in an in-memory version.",
            mistakes="Marking a field private and then accessing it from outside; Forgetting that readonly only blocks reassignment, not mutation",
            notes="Parameter properties (public readonly name) declare and assign in one place.",
            terms="Access modifier: public, private or protected visibility; Interface implementation: a class promising a shape",
            tasks="""
basic|Implement interface|Define an interface Named and a class that implements it.||Ada|implements|Add a name property.
basic|Readonly field|Create a class with a readonly id and log it.||1|readonly|Assign in the constructor.
intermediate|Private state|Create a class with a private xp and a getter total.||50|private, getter|Expose read-only access.
intermediate|Fluent method|Add a method returning this so calls can chain.||chain works|this|Return this.
advanced|Abstract base|Create an abstract class Shape with an abstract area() and a concrete Square.||16|abstract|Implement area in the subclass.
""",
            quiz="""
Which modifier prevents reassignment?|readonly;private;static;abstract|0|readonly blocks writes after construction.|Modifiers
What can a class implement?|Many interfaces;One interface only;No interfaces;Only abstract classes|0|Multiple interfaces are allowed.|Classes
""",
        ),
        C(
            "Advanced Types and Strictness", "a",
            "Use utility types such as Partial and Pick; Model exhaustive states; Handle null and undefined safely",
            "TypeScript's utility types derive new types from existing ones: Partial makes fields optional, Pick selects a subset and Record builds a map. Exhaustive checks with never and careful handling of null make impossible states unrepresentable.",
            'interface Student {\n  id: number;\n  name: string;\n  xp: number;\n}\n\ntype StudentPatch = Partial<Pick<Student, "name" | "xp">>;\ntype Roster = Record<string, Student>;\n\nfunction assertNever(value: never): never {\n  throw new Error(`Unhandled: ${value}`);\n}\n\nconst patch: StudentPatch = { xp: 800 };\nconst roster: Roster = { ada: { id: 1, name: "Ada", xp: 750 } };\nconsole.log(patch.xp, roster.ada.name, typeof assertNever);',
            "800 Ada function",
            syntax='Partial<T>\nPick<T, "a" | "b">\nOmit<T, "id">\nRecord<string, T>\nfunction assertNever(v: never): never { throw new Error(); }',
            real="A PATCH endpoint accepts Partial<Student> so callers send only the fields they change.",
            mistakes="Using Partial everywhere and losing required-field guarantees; Reaching for type assertions instead of narrowing",
            notes="Unknown plus narrowing is safer than a cast with as.",
            terms="Utility type: a built-in generic that transforms a type; Exhaustive check: proving every union member is handled",
            tasks="""
basic|Partial update|Create a Partial<Student> object with only one field set.||{xp: 800}|Partial|Optional fields.
basic|Pick fields|Use Pick to create a type with only name and xp.||2 fields|Pick|Pass a union of keys.
intermediate|Record map|Build a Record<string, number> of three scores.||3 entries|Record|Keys are strings.
intermediate|Omit id|Create a type for a new student without the id field.||no id|Omit|Omit "id".
advanced|Exhaustive status|Model a union of three statuses and handle all with a switch plus assertNever.||3 handled|never|Default calls assertNever.
""",
            quiz="""
What does Partial<T> do?|Makes every field optional;Removes fields;Adds an id;Freezes the type|0|It creates an optional version.|Utility types
What type should an unhandled union case be?|never;any;void;unknown|0|never proves the case is impossible.|Exhaustiveness
""",
        ),
    ],
    comment="// ",
)
