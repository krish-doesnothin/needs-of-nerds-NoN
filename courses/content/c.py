from courses.content.base import chapter as C, course

COURSE = course(
    "c", "C", "core", "Beginner", "C", "#6E8AFF", 24,
    "The foundation language behind operating systems.",
    "C teaches you what actually happens: memory addresses, pointers, arrays and manual "
    "allocation. Learning C makes every other language easier to understand, because the "
    "machinery underneath stops being magic.",
    [
        C(
            "Introduction to C", "b",
            "Compile and run a C program; Understand main() and the return value; Use printf with format specifiers",
            "C is a small, compiled language created by Dennis Ritchie in 1972 and still used for operating system kernels, embedded devices and language runtimes. A C program is compiled to machine code, so you get fast execution and direct access to memory, but you manage that memory yourself.",
            '#include <stdio.h>\n\nint main(void) {\n    printf("Hello, nerd!\\n");\n    return 0;\n}',
            "Hello, nerd!",
            syntax='#include <stdio.h>\nint main(void) { ... return 0; }\nprintf("format", values);',
            real="The Linux kernel, SQLite and most language interpreters are written in C.",
            mistakes="Forgetting the semicolon at the end of a statement; Omitting \\n so output runs together",
            notes="Compile with gcc hello.c -o hello, then run ./hello.",
            terms="Compiler: a program that translates source code into machine code; Format specifier: a placeholder such as %d in printf",
            quiz="""
Which header declares printf?|<stdio.h>;<stdlib.h>;<string.h>;<math.h>|0|printf lives in stdio.h.|Headers
What should main return on success?|0;1;-1;void|0|Zero signals success to the shell.|Main
""",
        ),
        C(
            "Variables and Data Types", "b",
            "Declare int, float, double and char variables; Use format specifiers correctly; Understand fixed-width types",
            "C requires you to declare the type of every variable before using it. int stores whole numbers, float and double store decimals, and char stores a single character. Sizes depend on the platform, which is why stdint.h provides fixed-width types such as int32_t.",
            '#include <stdio.h>\n\nint main(void) {\n    int age = 25;\n    double height = 1.72;\n    char grade = \'A\';\n    printf("%d %.2f %c\\n", age, height, grade);\n    return 0;\n}',
            "25 1.72 A",
            syntax='int count = 10;\ndouble price = 9.99;\nchar letter = \'x\';\nprintf("%d %f %c", count, price, letter);',
            real="A sensor firmware stores temperature as a float and a device id as an unsigned int.",
            mistakes="Using %d for a double, which prints garbage; Assigning a string to a char",
            notes="printf specifiers: %d int, %f double, %c char, %s string, %u unsigned.",
            terms="Declaration: telling the compiler a variable's name and type; Fixed-width type: an integer with a guaranteed number of bits",
            quiz="""
Which specifier prints a double?|%f;%d;%c;%s|0|%f prints floating point values.|Format specifiers
What does sizeof return?|A size in bytes;The value's type;The variable name;A pointer|0|sizeof measures storage.|Sizes
""",
        ),
        C(
            "Conditionals and Loops", "b",
            "Write if, else if and else branches; Repeat work with for and while; Use break and continue",
            "C conditions use the same comparison operators as most languages, with 0 meaning false and any non-zero value meaning true. Loops repeat a block: for is typical when counting, while when the end condition is unknown. break leaves a loop and continue skips to the next iteration.",
            '#include <stdio.h>\n\nint main(void) {\n    int total = 0;\n    for (int i = 1; i <= 5; i++) {\n        if (i % 2 == 0) continue;\n        total += i;\n    }\n    printf("Odd sum: %d\\n", total);\n    return 0;\n}',
            "Odd sum: 9",
            syntax='if (a > b) { ... } else if (a == b) { ... } else { ... }\nfor (int i = 0; i < n; i++) { ... }\nwhile (condition) { ... }',
            real="An embedded controller loops until a button is pressed and skips debounce readings.",
            mistakes="Writing if (a = b) instead of a == b; Forgetting braces and changing which statement belongs to the branch",
            notes="Always use braces, even for a single statement, to prevent later bugs.",
            terms="Condition: an expression evaluated as zero or non-zero; Iteration: one pass through a loop body",
            quiz="""
Which operator compares two values?|==;=;!= only;=>|0|= assigns, == compares.|Comparison
What does continue do?|Skips to the next iteration;Exits the loop;Exits the program;Restarts the loop|0|It jumps to the loop's update step.|Loop control
""",
        ),
        C(
            "Functions and Scope", "i",
            "Declare and call functions; Pass arguments by value; Use prototypes and return values",
            "Functions break a C program into testable pieces. Arguments are passed by value, so a function receives copies unless you pass a pointer. A prototype tells the compiler the signature before the definition, which keeps code readable when functions are defined later.",
            '#include <stdio.h>\n\nint square(int n);\n\nint main(void) {\n    printf("%d\\n", square(6));\n    return 0;\n}\n\nint square(int n) {\n    return n * n;\n}',
            "36",
            syntax='return_type name(parameters);\n\nint add(int a, int b) {\n    return a + b;\n}',
            real="A firmware library exposes small functions such as read_sensor() and clamp_value().",
            mistakes="Calling a function before declaring its prototype; Forgetting the return statement in a non-void function",
            notes="C passes arguments by value; use pointers when the function must modify the caller's variable.",
            terms="Prototype: a declaration of a function's signature; Scope: the region where a name is visible",
            quiz="""
How are arguments passed in C by default?|By value;By reference;By name;By pointer automatically|0|The function gets copies.|Calling
What does a prototype provide?|The function signature before use;The function body;Memory allocation;Debugging output|0|It lets the compiler type-check calls.|Prototypes
""",
        ),
        C(
            "Arrays and Strings", "i",
            "Create fixed-size arrays; Iterate with loops; Use null-terminated strings and string.h",
            "An array stores a fixed number of same-type elements in contiguous memory. A C string is simply a char array ending with a null byte '\\0', and functions such as strlen and strcpy rely on that terminator. Indexes start at 0 and no bounds checking happens for you.",
            '#include <stdio.h>\n#include <string.h>\n\nint main(void) {\n    int scores[3] = {72, 91, 65};\n    char name[] = "Ada";\n    printf("%d %d\\n", scores[0], scores[2]);\n    printf("%s has %zu characters\\n", name, strlen(name));\n    return 0;\n}',
            "72 65\nAda has 3 characters",
            syntax='int values[5];\nint scores[3] = {1, 2, 3};\nchar text[] = "hello";\nstrlen(text);',
            real="A game keeps the player's top ten scores in a fixed-size array.",
            mistakes="Reading past the end of an array; Forgetting space for the terminating null byte",
            notes="C never checks array bounds, so an out-of-range index is undefined behaviour.",
            terms="Array: a fixed block of same-type elements; Null terminator: the '\\0' byte that ends a C string",
            quiz="""
How does C know where a string ends?|A null byte;A length prefix;A newline;A semicolon|0|'\\0' terminates strings.|Strings
What happens when you index past an array?|Undefined behaviour;A safe error;Python-style exception;The array grows|0|C does not check bounds.|Memory
""",
        ),
        C(
            "Pointers and Memory", "a",
            "Declare and dereference pointers; Allocate memory with malloc and free; Avoid dangling pointers",
            "A pointer stores the address of another value. The & operator takes an address and * reads or writes through a pointer. Dynamic memory from malloc lives until you call free, so every allocation needs an owner that releases it.",
            '#include <stdio.h>\n#include <stdlib.h>\n\nint main(void) {\n    int *numbers = malloc(3 * sizeof(int));\n    if (numbers == NULL) return 1;\n    for (int i = 0; i < 3; i++) numbers[i] = (i + 1) * 10;\n    printf("%d %d\\n", numbers[0], numbers[2]);\n    free(numbers);\n    return 0;\n}',
            "10 30",
            syntax='int x = 5;\nint *p = &x;\nprintf("%d", *p);\n\nint *arr = malloc(n * sizeof(int));\nfree(arr);',
            real="A dynamic array that grows with user input cannot exist in C without heap allocation.",
            mistakes="Forgetting to free allocated memory; Using a pointer after freeing it",
            notes="After free(p), set p = NULL so accidental reuse fails loudly while debugging.",
            terms="Pointer: a variable holding a memory address; Dangling pointer: a pointer to memory that has been freed",
            quiz="""
Which operator gives a variable's address?|&;*;%;->|0|& takes the address.|Operators
What must follow malloc?|free;delete;clear;release|0|Every allocation needs release.|Memory
""",
        ),
        C(
            "Structs and File I/O", "a",
            "Group data with structs; Read and write text files; Use typedef for readable types",
            "A struct groups related fields into one type, which is how C models records such as a student or a sensor reading. File I/O uses FILE pointers with fopen, fprintf and fscanf, and fclose flushes buffered writes. Always check whether fopen returned NULL.",
            '#include <stdio.h>\n\ntypedef struct {\n    char name[32];\n    int xp;\n} Student;\n\nint main(void) {\n    Student ada = {"Ada", 750};\n    FILE *file = fopen("student.txt", "w");\n    if (file == NULL) return 1;\n    fprintf(file, "%s %d\\n", ada.name, ada.xp);\n    fclose(file);\n    printf("%s has %d XP\\n", ada.name, ada.xp);\n    return 0;\n}',
            "Ada has 750 XP",
            syntax='typedef struct { int x; int y; } Point;\n\nFILE *f = fopen("data.txt", "w");\nfprintf(f, "%d", value);\nfclose(f);',
            real="Every binary file format, from images to network packets, is a structured layout like a struct.",
            mistakes="Not checking fopen for NULL; Using fclose on a file that failed to open",
            notes="Use \"r\", \"w\", \"a\" modes, and fgets for reading lines safely.",
            terms="Struct: a user-defined type grouping named fields; File stream: a buffered connection to a file",
            quiz="""
Which groups related fields?|struct;union only;enum;array|0|A struct creates a record type.|Structs
What should you check after fopen?|Whether the pointer is NULL;The file size;The file mode;The line count|0|A failed open returns NULL.|Files
""",
        ),
    ],
)
