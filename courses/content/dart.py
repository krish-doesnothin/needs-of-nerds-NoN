from courses.content.base import chapter as C, course

COURSE = course(
    "dart", "Dart", "modern", "Intermediate", "Da", "#0175C2", 18,
    "The language behind cross-platform Flutter apps.",
    "Dart is a client-optimised language with sound null safety, familiar object-oriented syntax and "
    "async support. Flutter compiles Dart to native code for Android, iOS, web and desktop, which "
    "makes it a practical choice for cross-platform apps.",
    [
        C(
            "Introduction to Dart", "b",
            "Write a main function; Use print and string interpolation; Choose between var, final and const",
            "Dart programs start at main and can be written as a single file. var infers a type, final is assigned once at runtime and const is a compile-time constant. String interpolation uses $name or ${expression}.",
            'void main() {\n  var name = "Ada";\n  final xp = 750;\n  const passMark = 60;\n  print("Hello, $name");\n  print("XP: $xp, pass mark: $passMark");\n}',
            "Hello, Ada\nXP: 750, pass mark: 60",
            syntax='void main() {\n  var name = "Ada";\n  final count = 1;\n  const size = 3;\n  print("value $name");\n}',
            real="A Flutter app uses one Dart codebase for Android and iOS instead of two native projects.",
            mistakes="Reassigning a final variable; Using const with a value only known at runtime",
            notes="DartPad runs Dart in the browser; flutter run builds an app.",
            terms="final: a variable assigned once at runtime; const: a value known and fixed at compile time",
            tasks="""
basic|Hello Dart|Print Hello, nerd! from main.||Hello, nerd!|print|Declare void main.
basic|Two lines|Print your name and language on two lines.||Ada\nDart|print|Two calls.
intermediate|Interpolation|Print Ada has 750 XP using interpolation.||Ada has 750 XP|interpolation|Use $variable.
intermediate|final vs const|Declare a final and a const value and print both.||1 3|final, const|Pick literal values.
advanced|Expression interpolation|Print the result of 6 * 7 inside a sentence using ${}.||The answer is 42|interpolation|Use ${expression}.
""",
            quiz="""
Which value is fixed at compile time?|const;final;var;late|0|const requires a compile-time constant.|Declarations
Where does a Dart program start?|main;run;init;start|0|Execution begins at main.|Programs
""",
        ),
        C(
            "Types and Null Safety", "b",
            "Declare typed variables; Use nullable types; Handle null with ?., ?? and !",
            "Dart has sound null safety: a String cannot be null unless declared String?. The ?. operator calls a method only when the value exists, ?? supplies a fallback and ! asserts non-null (and throws if wrong). Soundness means the compiler catches most null bugs.",
            'void main() {\n  String name = "Ada";\n  String? nickname;\n  int? age;\n\n  print(nickname ?? "no nickname");\n  print(age?.isEven);\n  print("$name is ${age ?? "unknown"} years old");\n}',
            "no nickname\nnull\nAda is unknown years old",
            syntax='int count = 3;\ndouble ratio = 0.5;\nString? maybe;\nvalue?.length\nvalue ?? fallback',
            real="Flutter widgets frequently accept nullable callbacks and handle absence with ?. and ??.",
            mistakes="Using ! on a value that might be null and crashing; Forgetting that int and double are distinct types",
            notes="Prefer ?? and pattern checks over ! in production code.",
            terms="Nullable type: a type that permits null, written with ?; Null assertion: ! promising a value is not null",
            tasks="""
basic|Typed variable|Declare an int, a double and a String and print them.||1 1.5 Ada|types|Annotate each.
basic|Nullable fallback|Declare a nullable String and print a fallback with ??||guest|??|Leave it unassigned.
intermediate|Safe method call|Print the length of a nullable String with ?. and a fallback.||0|?.|Combine with ??.
intermediate|Parse a number|Use int.tryParse on "42" and print the result.||42|tryParse|It returns int?.
advanced|Nullable record|Declare a nullable int, add 1 only when present and print the sum or 0.||42|if, null|Null check before use.
""",
            quiz="""
What does String? allow?|null;Only empty strings;Only numbers;Nothing|0|The ? makes the type nullable.|Null safety
What does ?? do?|Supplies a fallback when null;Forces non-null;Compares values;Converts types|0|It returns the right side when null.|Operators
""",
        ),
        C(
            "Functions and Collections", "b",
            "Define functions with optional parameters; Use List and Map; Transform with map and where",
            "Dart functions declare parameter and return types, and support optional named parameters with defaults. List and Map are the core collections, with map, where and reduce for transformation. Arrow syntax keeps one-expression functions short.",
            'List<int> passing(List<int> scores) =>\n    scores.where((s) => s >= 70).map((s) => s + 5).toList();\n\nString greet({String name = "nerd"}) => "Hello, $name";\n\nvoid main() {\n  print(greet());\n  print(passing([72, 91, 65]));\n  final xp = {"Ada": 750};\n  print(xp["Ada"]);\n  print([1, 2, 3].reduce((a, b) => a + b));\n}',
            "Hello, nerd\n[77, 96]\n750\n6",
            syntax='int add(int a, {int b = 0}) => a + b;\nlist.where((x) => x > 0)\nlist.map((x) => x * 2).toList()\nlist.reduce((a, b) => a + b)',
            real="A Flutter list view filters and maps model data before rendering widgets.",
            mistakes="Forgetting toList() after map and expecting a List; Using positional where named parameters were declared",
            notes="Named parameters use braces; required marks a named parameter as mandatory.",
            terms="Named parameter: an optional parameter passed by name in braces; Iterable: a lazily evaluated sequence",
            tasks="""
basic|Add function|Write int add(int a, int b) and print add(2, 3).||5|functions|Return an int.
basic|Named parameter|Write greet({String name = "nerd"}) and print greet().||Hello, nerd|named parameters|Use braces.
intermediate|Filter a list|Print only values above 10 from a list.||[20]|where|Call toList.
intermediate|Map a list|Print squares of [1, 2, 3].||[1, 4, 9]|map|Use toList.
advanced|Map lookup|Create a Map<String, int> and print a value with a fallback.||750|Map|Use [] with ??.
""",
            quiz="""
Which parameters are optional by default?|Named parameters in braces;Positional parameters;Required only;All parameters|0|Braces mark named optionals.|Functions
Which method filters an iterable?|where;map;reduce;toList|0|where keeps matching items.|Collections
""",
        ),
        C(
            "Classes and Inheritance", "i",
            "Define classes with constructors; Use named and factory constructors; Extend classes and mix in behaviour",
            "Dart classes use constructors declared in the class body, with named constructors for alternatives. Fields are final when they should not change. extends shares implementation, and with adds mixin behaviour without multiple inheritance.",
            'mixin Describable {\n  String describe() => "$runtimeType ready";\n}\n\nclass Student {\n  final String name;\n  int xp;\n\n  Student(this.name, {this.xp = 0});\n  Student.fresh(this.name) : xp = 0;\n\n  void addXp(int amount) => xp += amount;\n\n  @override\n  String toString() => "$name: $xp XP";\n}\n\nclass Mentor extends Student with Describable {\n  Mentor(super.name, {super.xp = 0});\n}\n\nvoid main() {\n  final ada = Student.fresh("Ada")..addXp(50);\n  print(ada);\n  print(Mentor("Grace", xp: 900).describe());\n}',
            "Ada: 50 XP\nMentor ready",
            syntax='class X {\n  final String name;\n  X(this.name);\n  X.named(this.name);\n}\nclass Y extends X { Y(super.name); }\nmixin M { }\nclass Z with M { }',
            real="Flutter models are immutable classes, and mixins share animation or validation behaviour.",
            mistakes="Forgetting that final fields must be set in the constructor; Using extends when a mixin is the right tool",
            notes="Cascade syntax (..) calls several methods on the same object.",
            terms="Named constructor: an alternative constructor such as Student.fresh; Mixin: reusable behaviour added with with",
            tasks="""
basic|Simple class|Create a class with a final name and print an instance.||Ada|class|Use a constructor parameter.
basic|toString override|Override toString so printing shows the name.||Ada|@override|Return a string.
intermediate|Named constructor|Add Student.fresh that sets xp to 0 and use it.||0|named constructor|Use : xp = 0.
intermediate|Mutable field|Add addXp that updates a non-final xp field.||50|mutation|Remove final.
advanced|Mixin behaviour|Create a mixin with describe() and apply it to a subclass.||ready|mixin, with|Use the with keyword.
""",
            quiz="""
Which adds reusable behaviour without inheritance?|A mixin;An interface;A factory;A constant|0|Mixins are applied with with.|Mixins
What does final mean for a field?|It cannot be reassigned;It is private;It is static;It is optional|0|Final fields are set once.|Fields
""",
        ),
        C(
            "Futures, Streams and Async", "a",
            "Return values asynchronously with Future; Use async and await; Consume a Stream of events",
            "Dart's event loop handles asynchronous work through Future for one value and Stream for many. Marking a function async lets you await results, and try/catch handles failures. Streams support listening to repeated events, such as input or database changes.",
            'Future<int> loadScore(String id) async {\n  await Future.delayed(const Duration(milliseconds: 10));\n  if (id.isEmpty) throw ArgumentError("missing id");\n  return 42;\n}\n\nStream<int> countdown(int from) async* {\n  for (var i = from; i > 0; i--) {\n    yield i;\n  }\n}\n\nFuture<void> main() async {\n  try {\n    print(await loadScore("ada"));\n  } catch (error) {\n    print("error: $error");\n  }\n  await for (final value in countdown(3)) {\n    print(value);\n  }\n}',
            "42\n3\n2\n1",
            syntax='Future<int> load() async { return 1; }\nawait load();\nStream<int> ticks() async* { yield 1; }\nawait for (final v in ticks()) { }',
            real="A weather screen shows a loading state while a Future resolves and rebuilds when data arrives.",
            mistakes="Forgetting await and printing a Future instance; Not handling a rejected Future, which surfaces as an uncaught error",
            notes="Use Future.wait to run several futures concurrently and collect their results.",
            terms="Future: a value that will be available later; Stream: a sequence of asynchronous events",
            tasks="""
basic|Async value|Write a function returning Future<int> with 42 and print it with await.||42|Future, async|Use await inside main.
basic|Error handling|Make an async function throw and catch it, printing the message.||failed|try/catch|Throw inside async.
intermediate|Delay|Write a function that awaits Future.delayed and returns done.||done|Future.delayed|Pass a Duration.
intermediate|Stream values|Create a stream yielding 1, 2 and 3, then print each.||1 2 3|async*, yield|Use await for.
advanced|Parallel futures|Run two futures with Future.wait and print both results.||[1, 2]|Future.wait|Await the list.
""",
            quiz="""
What represents a single asynchronous value?|Future;Stream;List;Map|0|Future resolves once.|Async
Which keyword produces stream values?|yield;return;await;emit|0|async* functions yield values.|Streams
""",
        ),
    ],
    comment="// ",
)
