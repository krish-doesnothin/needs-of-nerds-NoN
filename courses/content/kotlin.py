from courses.content.base import chapter as C, course

COURSE = course(
    "kotlin", "Kotlin", "modern", "Intermediate", "Kt", "#7F52FF", 20,
    "Concise, null-safe code for Android and beyond.",
    "Kotlin runs on the JVM and is the preferred language for Android. It removes boilerplate with "
    "data classes, makes nullability part of the type system and adds coroutines for readable "
    "asynchronous code.",
    [
        C(
            "Introduction to Kotlin", "b",
            "Write a main function; Use val and var; Print with println",
            "Kotlin is a statically typed language that compiles to JVM bytecode (and other targets). Programs start in main, and top-level functions need no class wrapper. val declares a read-only reference and var a mutable one.",
            'fun main() {\n    val name = "Ada"\n    var xp = 750\n    xp += 50\n    println("Hello, $name")\n    println("XP: $xp")\n}',
            "Hello, Ada\nXP: 800",
            syntax='fun main() {\n    val name = "Ada"\n    var count = 0\n    println("text $name")\n}',
            real="Android apps, backend services and Gradle build scripts are commonly written in Kotlin.",
            mistakes="Using var everywhere instead of preferring val; Forgetting string templates use $ rather than {}",
            notes="Compile with kotlinc file.kt -include-runtime -d app.jar, or use the Kotlin playground.",
            terms="val: a read-only reference; String template: embedding a value in a string with $",
            tasks="""
basic|Hello Kotlin|Print Hello, nerd! from main.||Hello, nerd!|println|Top-level main needs no class.
basic|Two lines|Print your name and language on two lines.||Ada\nKotlin|println|Two calls.
intermediate|Mutable counter|Declare var xp = 750, add 50 and print the result.||800|var|Reassign with +=.
intermediate|Template string|Print Ada has 750 XP using a string template.||Ada has 750 XP|templates|Use $variable.
advanced|Type output|Print the inferred types of a string, int and double using reflection-free code comments.||explained|types|Kotlin infers types at compile time.
""",
            quiz="""
Which keyword declares a read-only reference?|val;var;let;const|0|val cannot be reassigned.|Declarations
Where does a Kotlin program start?|main;init;start;run|0|Execution begins in main.|Programs
""",
        ),
        C(
            "Types and Null Safety", "b",
            "Use nullable types; Handle null with ?. and ?:; Avoid the !! operator",
            "Kotlin's type system tracks nullability: String cannot be null while String? can. Safe call ?. and the Elvis operator ?: handle absence without crashes, and smart casts remove the need for repetitive checks.",
            'fun main() {\n    val name: String? = null\n    val display = name ?: "guest"\n    val length = name?.length ?: 0\n    println("Hello, $display ($length characters)")\n\n    val level: Any = 3\n    if (level is Int) {\n        println(level + 1)\n    }\n}',
            "Hello, guest (0 characters)\n4",
            syntax='var name: String? = null\nname?.length\nval value = name ?: "default"\nif (x is Int) { x + 1 }',
            real="Android UI code avoids crashes by modelling missing data as nullable and handling it explicitly.",
            mistakes="Using !! and crashing on null; Comparing nullable values with == when a safe call is needed",
            notes="Prefer ?: and early returns over !! in production code.",
            terms="Nullable type: a type that may hold null, written with ?; Elvis operator: ?: supplying a fallback value",
            tasks="""
basic|Nullable string|Declare a nullable string, assign null and print a fallback with ?:.||guest|?:|Use the Elvis operator.
basic|Safe length|Print the length of a nullable string safely, or 0.||0|?.|Chain ?.length.
intermediate|Smart cast|Check whether an Any value is a String and print its uppercase form.||ADA|is, smart cast|Cast automatically after the check.
intermediate|Elvis chain|Read a nullable value and use a default when it is null, then print it.||default|?:|One expression.
advanced|Avoid the bang|Rewrite a !! expression using ?: and explain the risk in a comment.||safe|!! risk|Crash on null.
""",
            quiz="""
What does String? mean?|A string that may be null;A required string;A generic type;A compile error|0|The question mark allows null.|Null safety
What does ?: provide?|A fallback value;A null assertion;A cast;A loop|0|It returns the right side when the left is null.|Operators
""",
        ),
        C(
            "Functions and Collections", "b",
            "Define functions with default arguments; Transform lists with map and filter; Use lambda syntax",
            "Kotlin functions use fun and support default and named arguments. Collections such as List and Map come with functional operators: map transforms, filter selects and sum adds. A lambda is written inside braces with it as the default parameter name.",
            'fun greet(name: String = "nerd"): String = "Hello, $name"\n\nfun main() {\n    val scores = listOf(72, 91, 65, 88)\n    val passing = scores.filter { it >= 70 }.map { it + 5 }\n    println(greet())\n    println(passing)\n    println(scores.sum())\n}',
            "Hello, nerd\n[77, 96, 93]\n316",
            syntax='fun add(a: Int, b: Int = 0): Int = a + b\nlist.filter { it > 0 }\nlist.map { it * 2 }\nlist.sum()',
            real="A dashboard transforms API lists with filter and map, keeping code close to intent.",
            mistakes="Forgetting the implicit it parameter inside a single-argument lambda; Assuming map modifies the original list",
            notes="Kotlin collections are read-only by default; use mutableListOf when you need changes.",
            terms="Lambda: an anonymous function written in braces; Immutable list: a list that cannot be modified",
            tasks="""
basic|Add function|Write fun add(a: Int, b: Int) and print add(2, 3).||5|functions|Use expression body.
basic|Default argument|Write greet(name: String = "nerd") and print greet().||Hello, nerd|default arguments|Default in the signature.
intermediate|Filter evens|Print only evens from a list of numbers.||[2, 4]|filter|Use it % 2 == 0.
intermediate|Map squares|Print squares of a list of numbers.||[1, 4, 9]|map|it * it.
advanced|Sum of squares|Print the sum of squares of odd numbers from 1 to 10.||165|filter, map, sum|Chain three operators.
""",
            quiz="""
What is it inside a lambda?|The implicit single parameter;The receiver;The return value;The class|0|Single-argument lambdas name it it.|Lambdas
Which function keeps matching items?|filter;map;sum;flatMap|0|filter returns a new list.|Collections
""",
        ),
        C(
            "Classes and Data Classes", "i",
            "Declare classes and constructors; Use data classes for value types; Add methods and properties",
            "A Kotlin class declares its primary constructor in the class header, and val or var parameters become properties. data class generates equals, hashCode, toString and copy, which makes modelling records almost free.",
            'data class Student(val name: String, val xp: Int = 0) {\n    val level: String\n        get() = if (xp >= 150) "Explorer" else "Beginner"\n\n    fun addXp(amount: Int): Student = copy(xp = xp + amount)\n}\n\nfun main() {\n    val ada = Student("Ada", 100)\n    val updated = ada.addXp(75)\n    println(ada)\n    println(updated.level)\n}',
            "Student(name=Ada, xp=100)\nExplorer",
            syntax='class X(val a: Int) { }\ndata class P(val x: Int, val y: Int)\nval p = P(1, 2).copy(x = 3)',
            real="API response models are data classes, so debugging prints readable values and comparisons work.",
            mistakes="Using a regular class where a data class gives equality for free; Mutating state when an immutable copy is safer",
            notes="copy() creates a new instance with selected fields changed.",
            terms="Primary constructor: the constructor declared in the class header; Data class: a class with generated value methods",
            tasks="""
basic|Simple class|Create a class with one val property and print it.||Ada|class|Property in the constructor.
basic|Data class|Create a data class Point(x, y) and print an instance.||Point(x=1, y=2)|data class|toString is generated.
intermediate|Copy update|Copy a data class instance changing one field and print both.||updated value|copy()|Keep the original unchanged.
intermediate|Computed property|Add a val total with a custom getter.||15|getter|Use get() =.
advanced|Student domain|Model Student with addXp returning a copy and a level property.||Explorer|data class|Do not mutate the original.
""",
            quiz="""
What does data class generate?|equals, hashCode, toString and copy;Nothing;Only getters;Only a constructor|0|Value semantics come for free.|Data classes
What does copy() do?|Creates a modified new instance;Mutates in place;Deletes the object;Clones by reference|0|The original stays unchanged.|Copying
""",
        ),
        C(
            "Coroutines and Extensions", "a",
            "Suspend work with coroutines; Launch concurrent tasks; Extend existing types without inheritance",
            "Coroutines let you write asynchronous code that reads like sequential code. A suspend function can pause without blocking a thread, and coroutineScope runs children concurrently. Extension functions add methods to existing types without changing them.",
            'import kotlinx.coroutines.*\n\nfun String.shout(): String = uppercase() + "!"\n\nsuspend fun fetchScore(id: Int): Int {\n    delay(10)\n    return id * 10\n}\n\nfun main() = runBlocking {\n    println("kotlin".shout())\n    val scores = listOf(1, 2, 3).map { async { fetchScore(it) } }.awaitAll()\n    println(scores)\n}',
            "KOTLIN!\n[10, 20, 30]",
            syntax='suspend fun work(): Int { delay(10); return 1 }\nrunBlocking { launch { } }\nfun String.shout() = uppercase()',
            real="Android apps fetch network data in coroutines so the UI thread never blocks.",
            mistakes="Calling a suspend function outside a coroutine scope; Launching work and never awaiting it",
            notes="Use viewModelScope or lifecycleScope in Android; runBlocking only in main or tests.",
            terms="Coroutine: a light-weight suspendable computation; Extension function: a function added to an existing type",
            tasks="""
basic|Extension function|Add a shout() extension to String and print kotlin.shout().||KOTLIN!|extension|Use fun String.shout().
basic|Suspend function|Write a suspend function that delays and returns 42, then print it in runBlocking.||42|suspend|Call it inside runBlocking.
intermediate|Launch two tasks|Launch two coroutines that print and wait for both to finish.||two lines|launch, joinAll|Keep the Job references.
intermediate|Async results|Fetch two values with async and print both results.||[10, 20]|async, await|await inside the coroutine.
advanced|Parallel map|Fetch a score for three ids concurrently and print the list.||[10, 20, 30]|async, awaitAll|Map to async then awaitAll.
""",
            quiz="""
What can a suspend function do?|Pause without blocking a thread;Run on the UI thread only;Replace classes;Start processes|0|Suspension frees the thread.|Coroutines
What is an extension function?|A function added to an existing type;A subclass;A lambda;A property delegate|0|It extends without inheritance.|Extensions
""",
        ),
    ],
    comment="// ",
)
