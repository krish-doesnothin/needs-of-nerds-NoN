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
            quiz="""
Which list grows automatically?|ArrayList;int[];String[];char[]|0|ArrayList resizes as needed.|Collections
What is a checked exception?|One the compiler requires you to handle;One that never occurs;A syntax error;An unchecked runtime bug|0|It must be caught or declared.|Exceptions
""",
        ),
    ],
)
