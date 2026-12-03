from courses.content.base import chapter as C, course

COURSE = course(
    "java", "Java", "core", "Intermediate", "J", "#F89820", 30,
    "Write once, run anywhere with strong typing.",
    "Java runs on the JVM, which is why the same compiled program works on servers, phones and "
    "embedded devices. This course covers types, control flow, classes, inheritance, interfaces "
    "and the collections framework, with the discipline of checked exceptions and static typing.",
    [
        C(
            "Introduction to Java", "b",
            "Compile with javac and run with java; Understand the JVM; Write a main method with System.out",
            "Java is a compiled language that targets the Java Virtual Machine instead of a single operating system. Source files end in .java, compile to .class bytecode and run anywhere a JVM exists. Every application starts at a main method with a specific signature.",
            'public class Main {\n    public static void main(String[] args) {\n        System.out.println("Hello, nerd!");\n        System.out.println("Running on the JVM.");\n    }\n}',
            "Hello, nerd!\nRunning on the JVM.",
            syntax='public class Main {\n    public static void main(String[] args) {\n        System.out.println("text");\n    }\n}',
            real="Banks and large enterprises run Java services because the JVM is stable and portable.",
            mistakes="Naming the file differently from the public class; Using println without System.out",
            notes="Compile with javac Main.java and run with java Main (no .class extension).",
            terms="JVM: the virtual machine that executes Java bytecode; Bytecode: compiled instructions for the JVM",
            tasks="""
basic|Hello world|Print Hello, nerd! from main.||Hello, nerd!|System.out|End the statement with a semicolon.
basic|Three lines|Print your name, course and level on three lines.||Ada\nJava\nBeginner|println|One call per line.
intermediate|Print numbers|Print the numbers 1 to 5 separated by spaces using print.||1 2 3 4 5|print, loops|Use print and a trailing println.
intermediate|Arithmetic|Print the sum, difference and product of 12 and 4.||16 8 48|operators|One println per result.
advanced|Command-line args|Print each command-line argument on its own line, or no args when empty.||no args|args array, if|Check args.length.
""",
            quiz="""
Which command runs compiled Java?|java Main;javac Main;run Main.java;java Main.class|0|java starts the JVM with a class name.|Tooling
What does the JVM execute?|Bytecode;Source code;Machine code only;Python|0|javac produces bytecode.|JVM
""",
        ),
        C(
            "Variables and Types in Java", "b",
            "Use primitive types and String; Convert between types with casting; Read input with Scanner",
            "Java is statically typed: every variable has a type fixed at compile time. Primitives such as int and double store values directly, while String is an object. Explicit casting is required when narrowing, and Scanner reads console input.",
            'import java.util.Scanner;\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner input = new Scanner(System.in);\n        String name = input.nextLine();\n        int age = input.nextInt();\n        double height = 1.72;\n        System.out.println(name + " is " + age + " years old, " + height + "m tall.");\n    }\n}',
            "Ada is 25 years old, 1.72m tall.",
            syntax='int count = 10;\ndouble price = 9.99;\nboolean ready = true;\nString name = "Ada";\nint rounded = (int) price;',
            real="A payroll system stores salary as a double and employee id as a long.",
            mistakes="Comparing strings with == instead of equals(); Forgetting that integer division truncates",
            notes="Use Integer.parseInt(text) to convert a String to an int.",
            terms="Primitive: a basic type stored directly, such as int; Casting: converting one type to another",
            tasks="""
basic|Print an int|Declare an int with value 7 and print it.||7|int|Use println.
basic|String concatenation|Declare a name and an age and print them in one sentence.||Ada is 25|String, +|Concatenate with +.
intermediate|Cast a double|Store 9.99 in a double, cast it to int and print both.||9.99 9|casting|(int) truncates.
intermediate|Read two numbers|Read two ints with Scanner and print their sum.|4 5|9|Scanner|Use nextInt.
advanced|Parse a number|Read a String, convert it with Integer.parseInt and print double the value.|21|42|parseInt|Handle NumberFormatException.
""",
            quiz="""
How should two Strings be compared?|equals();==;compareTo only;!=|0|equals compares content.|Strings
What does (int) 9.99 produce?|9;10;9.99;Error|0|Casting truncates the fraction.|Casting
""",
        ),
        C(
            "Conditionals and Loops", "b",
            "Write if/else and switch statements; Use for, while and enhanced for; Work with arrays",
            "Java conditions use boolean expressions, and switch works with integers, strings and enums. Arrays have a fixed length accessed through the length field, and the enhanced for loop visits each element without an index.",
            'public class Main {\n    public static void main(String[] args) {\n        int[] scores = {72, 91, 65};\n        int total = 0;\n        for (int score : scores) {\n            total += score;\n        }\n        String band = total > 200 ? "strong" : "keep going";\n        System.out.println(total + " " + band);\n    }\n}',
            "228 strong",
            syntax='if (x > 0) { ... } else { ... }\nswitch (day) { case 1: ... break; default: ... }\nfor (int i = 0; i < n; i++) { ... }\nfor (int value : array) { ... }',
            real="A grading service maps a numeric score to a letter band with a switch on ranges.",
            mistakes="Forgetting break in a switch and falling through; Using array.length() instead of array.length",
            notes="Java has no truthiness: the condition in if must be a boolean expression.",
            terms="Enhanced for: a loop that visits each element of an array or collection; Fall-through: executing the next case because break was omitted",
            tasks="""
basic|Even or odd|Read an int and print even or odd.||8|even|%, if|Check n % 2 == 0.
basic|Sum an array|Create an int array and print the sum with an enhanced for loop.||15|arrays, loops|Accumulate.
intermediate|Grade switch|Read a score band 1-4 and print a grade using switch.|3|C|switch|Add break to each case.
intermediate|Countdown|Print 5 to 1 then Liftoff! using while.|5 4 3 2 1\nLiftoff!|while|Decrement inside the loop.
advanced|Prime check|Read n and print prime or not using trial division.|13|prime|for, %|Test up to sqrt(n).
""",
            quiz="""
What must a Java if condition be?|A boolean expression;Any number;A string;A method|0|Java has no truthiness.|Conditions
How do you read an array's length?|array.length;array.length();array.size;len(array)|0|length is a field for arrays.|Arrays
""",
        ),
        C(
            "Classes and Objects", "i",
            "Define classes with fields and methods; Write constructors and getters; Override toString",
            "A Java class defines fields (state) and methods (behaviour). Constructors initialise objects, and encapsulation keeps fields private behind getters and setters. Overriding toString makes objects readable in logs and printouts.",
            'class Student {\n    private final String name;\n    private int xp;\n\n    Student(String name, int xp) {\n        this.name = name;\n        this.xp = xp;\n    }\n\n    void addXp(int amount) { this.xp += amount; }\n\n    public String toString() { return name + ": " + xp + " XP"; }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Student ada = new Student("Ada", 50);\n        ada.addXp(25);\n        System.out.println(ada);\n    }\n}',
            "Ada: 75 XP",
            syntax='class Name {\n    private int value;\n    Name(int value) { this.value = value; }\n    public String toString() { return "text"; }\n}',
            real="Every entity in a Spring application is a class with private fields and behaviour.",
            mistakes="Using == to compare objects; Forgetting that this distinguishes a field from a parameter",
            notes="Use the @Override annotation before toString to catch signature mistakes.",
            terms="Constructor: a method that creates and initialises an object; Encapsulation: private state with public methods",
            tasks="""
basic|Student class|Create a Student class with name and xp and print the xp.||50|class|Add a getter.
basic|Rectangle|Create Rectangle with width, height and area().||12|class, methods|Return width * height.
intermediate|Account deposit|Create an Account class that rejects negative deposits.||150|encapsulation, if|Validate before adding.
intermediate|toString|Override toString so printing an object shows its name and xp.||Ada 50|toString|Use @Override.
advanced|Static counter|Add a static counter that tracks how many objects were created.||3|static|Increment in the constructor.
""",
            quiz="""
Which keyword refers to the current object?|this;self;me;super|0|this refers to the current instance.|Objects
What should override toString return?|A String;void;an int;nothing|0|It returns a readable representation.|toString
""",
        ),
        C(
            "Inheritance and Interfaces", "i",
            "Extend classes with extends; Implement interfaces; Apply polymorphism and @Override",
            "Inheritance lets a class reuse a parent, while interfaces declare behaviour that many classes can implement. A variable typed as an interface can hold any implementation, which is the basis of polymorphism in Java.",
            'interface Lesson {\n    String describe();\n}\n\nclass Quiz implements Lesson {\n    private final String title;\n    Quiz(String title) { this.title = title; }\n    public String describe() { return "Quiz: " + title; }\n}\n\npublic class Main {\n    public static void main(String[] args) {\n        Lesson lesson = new Quiz("Loops");\n        System.out.println(lesson.describe());\n    }\n}',
            "Quiz: Loops",
            syntax='class Child extends Parent { ... }\nclass Impl implements Interface {\n    public String method() { return "value"; }\n}',
            real="List is an interface; ArrayList and LinkedList are implementations your code does not need to care about.",
            mistakes="Forgetting public on an implemented interface method; Trying to extend more than one class",
            notes="A class can implement many interfaces but extend only one class.",
            terms="Interface: a contract of methods a class must provide; Polymorphism: one reference type, many implementations",
            tasks="""
basic|Animal hierarchy|Create Animal with speak() and Dog extending it.||Dog says woof|extends|Override speak.
basic|Shape interface|Define Shape with area() and implement Square.||16|implements|Return side * side.
intermediate|Payment interface|Create Payment with pay(amount) and two implementations that print different messages.||card: 20|interface, polymorphism|Loop over both.
intermediate|Call super|Override a method but include the parent result with super.||Lesson: Loops (quiz)|super|Concatenate.
advanced|Comparable records|Implement Comparable so a list of Student objects sorts by xp.||sorted|Comparable|Return Integer.compare.
""",
            quiz="""
How many classes can a Java class extend?|One;Two;Unlimited;None|0|Java has single class inheritance.|Inheritance
What is an interface?|A contract of methods;A class with fields;A type of loop;A package|0|Implementations must provide the methods.|Interfaces
""",
        ),
        C(
            "Collections and Exceptions", "a",
            "Use ArrayList and HashMap; Understand generics; Handle checked exceptions with try/catch",
            "The collections framework provides ArrayList for growable lists and HashMap for key lookups, both typed with generics so the compiler enforces element types. Java distinguishes checked exceptions, which must be handled or declared, from unchecked runtime exceptions.",
            'import java.util.ArrayList;\nimport java.util.HashMap;\n\npublic class Main {\n    public static void main(String[] args) {\n        ArrayList<String> skills = new ArrayList<>();\n        skills.add("Java");\n        skills.add("SQL");\n        HashMap<String, Integer> xp = new HashMap<>();\n        xp.put("Ada", 750);\n        System.out.println(skills.size() + " skills");\n        System.out.println(xp.get("Ada"));\n        try {\n            System.out.println(10 / 0);\n        } catch (ArithmeticException error) {\n            System.out.println("Cannot divide by zero");\n        }\n    }\n}',
            "2 skills\n750\nCannot divide by zero",
            syntax='List<String> items = new ArrayList<>();\nitems.add("x");\nMap<String, Integer> map = new HashMap<>();\nmap.put("a", 1);\ntry { ... } catch (IOException e) { ... }',
            real="An HTTP client must catch IOException, which is why Java forces you to think about failure.",
            mistakes="Using a raw type instead of a generic and losing compiler checks; Catching Exception and hiding specific bugs",
            notes="ConcurrentModificationException appears when you modify a collection inside its own foreach loop.",
            terms="Generic: a type parameter such as List<String>; Checked exception: an error the compiler requires you to handle",
            tasks="""
basic|List of skills|Create an ArrayList, add three skills and print the size.||3|ArrayList|Use add and size.
basic|Map lookup|Create a HashMap, put one entry and print its value.||750|HashMap|Use get.
intermediate|Sum a list|Create a list of integers and print their sum.||15|ArrayList, loops|Iterate and accumulate.
intermediate|Catch arithmetic error|Divide by zero inside try/catch and print a friendly message.||Cannot divide by zero|try/catch|Catch ArithmeticException.
advanced|Word frequency|Count word frequencies in a sentence with a HashMap and print the most frequent.||a: 2|HashMap|Use getOrDefault.
""",
            quiz="""
Which list grows automatically?|ArrayList;int[];String[];char[]|0|ArrayList resizes as needed.|Collections
What is a checked exception?|One the compiler requires you to handle;One that never occurs;A syntax error;An unchecked runtime bug|0|It must be caught or declared.|Exceptions
""",
        ),
    ],
)
