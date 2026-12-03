from courses.content.base import chapter as C, course

COURSE = course(
    "ruby", "Ruby", "modern", "Beginner", "Rb", "#CC342D", 18,
    "Elegant, expressive code that reads like English.",
    "Ruby was designed for programmer happiness. Everything is an object, blocks make iteration "
    "natural and Rails turned the language into a web powerhouse. This course covers the syntax, "
    "collections, classes and idiomatic blocks you need.",
    [
        C(
            "Introduction to Ruby", "b",
            "Run Ruby code with irb and ruby; Print with puts; Understand objects and methods",
            "Ruby is a dynamic, object-oriented language where everything — including numbers — is an object. puts prints a line and returns nil, while p shows the inspect form useful for debugging. The interactive irb session is ideal for experiments.",
            'name = "Ada"\nxp = 750\nputs "Hello, #{name}"\nputs "XP: #{xp}"\np xp.class',
            "Hello, Ada\nXP: 750\nInteger",
            syntax='name = "text"\nputs "Hi #{name}"\np value\nvalue.class',
            real="GitHub, Shopify and Basecamp run large Ruby on Rails applications.",
            mistakes="Using print when you need a newline; Assuming Ruby needs semicolons (it does not)",
            notes="Run a file with ruby app.rb, or start irb for a REPL.",
            terms="Object: every value in Ruby, with methods attached; puts: prints each argument on its own line",
            tasks="""
basic|Hello Ruby|Print Hello, nerd! with puts.||Hello, nerd!|puts|No semicolon needed.
basic|Two lines|Print your name and language on separate lines.||Ada\nRuby|puts|Two calls.
intermediate|Interpolation|Print Ada has 750 XP using a string interpolation.||Ada has 750 XP|interpolation|Use #{}.
intermediate|Inspect a value|Print the class of 42 and of "42".||Integer\nString|class|Use p.
advanced|Method chaining|Print the result of "ruby".upcase.reverse.||YBUR|methods|Chain calls left to right.
""",
            quiz="""
What does everything in Ruby inherit from?|Object;Class;Module;Kernel|0|All values are objects.|Objects
Which method prints with a newline?|puts;print;p only;echo|0|puts adds a newline.|Output
""",
        ),
        C(
            "Variables, Strings and Symbols", "b",
            "Use local variables and constants; Manipulate strings; Understand symbols as identifiers",
            "Ruby local variables are snake_case without sigils, and constants start with a capital letter. Strings support interpolation and a rich method set. Symbols are immutable interned strings, ideal as hash keys and identifiers.",
            'name = "Ada"\nrole = :admin\nxp = 750\n\nputs "#{name} is #{role} with #{xp} XP"\nputs name.upcase\nputs name.length\nputs role.to_s\n',
            "Ada is admin with 750 XP\nADA\n3\nadmin",
            syntax='name = "Ada"\nPI = 3.14159\nrole = :admin\n"text #{name}"\nname.upcase',
            real="Rails routes and configuration keys are symbols because they are cheap and immutable.",
            mistakes="Using a string where a symbol is expected as a hash key; Mutating a frozen string constant",
            notes="String methods ending in ! mutate, while versions without ! return a new string.",
            terms="Symbol: an immutable identifier such as :admin; Interpolation: embedding code in a double-quoted string with #{}",
            tasks="""
basic|Declare and print|Create a name variable and print Hello, <name>.||Hello, Ada|puts|Use interpolation.
basic|Uppercase|Print a word in uppercase and its length.||ADA 3|upcase, length|Two calls.
intermediate|Symbol output|Store :admin in a variable and print it as text.||admin|symbol|Use to_s.
intermediate|Substitution|Replace a word in a sentence using sub.||I love Ruby|sub|Use sub("Python", "Ruby").
advanced|String split|Split "a,b,c" into an array and print its size.||3|split|Separator argument.
""",
            quiz="""
Which is a symbol?|:admin;"admin";@admin;$admin|0|Symbols start with a colon.|Symbols
What does upcase return?|A new uppercase string;Nil;The same object mutated;An array|0|Non-bang methods return copies.|Strings
""",
        ),
        C(
            "Control Flow and Collections", "b",
            "Write if and unless statements; Iterate arrays with each; Use hashes for key-value data",
            "Ruby reads naturally: if, unless, while and until control flow, with trailing modifiers for one-liners. Arrays and hashes are core collections, and each, map and select express iteration clearly. Hash keys are usually symbols.",
            'scores = [72, 91, 65]\nstudent = { name: "Ada", xp: 750 }\n\nscores.each do |score|\n  puts "pass: #{score}" if score >= 70\nend\n\npassing = scores.select { |score| score >= 70 }.map { |score| score + 5 }\nputs passing.inspect\nputs student[:name]\n',
            "pass: 72\npass: 91\n[77, 96]\nAda",
            syntax='if x > 0 ... elsif x == 0 ... else ... end\nputs "hi" unless x.nil?\nitems.each { |item| ... }\nitems.map { |i| i * 2 }\nhash[:key]',
            real="A report generator selects rows with select and summarises them with reduce.",
            mistakes="Using each and expecting a transformed array (map is the right method); Forgetting that a hash lookup returns nil for a missing key",
            notes="select is Ruby's filter; reduce (or inject) folds a collection into one value.",
            terms="Block: code in do...end or braces passed to a method; Hash: a collection of key-value pairs",
            tasks="""
basic|Print numbers|Print 1 to 5 with each.||1 2 3 4 5|each|Range 1..5.
basic|Hash lookup|Create a hash with name and xp and print the name.||Ada|hash|Use student[:name].
intermediate|Select passing|Print scores of 70 or more from an array.||72 91|select|Use a block.
intermediate|Map squares|Print squares of [1, 2, 3].||[1, 4, 9]|map|Use inspect to see the array.
advanced|Word count|Count occurrences of words in a sentence with a hash.||{"a"=>2}|hash, each|Default value 0.
""",
            quiz="""
Which method transforms every element?|map;each;select;find|0|map returns the transformed collection.|Collections
What character starts a symbol?|:;@;$;#|0|:name is a symbol.|Syntax
""",
        ),
        C(
            "Classes and Modules", "i",
            "Define classes with initialize; Use attr_accessor and instance variables; Share behaviour with modules",
            "Ruby classes hold instance methods and state in @variables. attr_reader and attr_accessor generate getters and setters. Modules mix into classes to share behaviour, which avoids deep inheritance chains.",
            'module Describable\n  def summary\n    "#{name}: #{xp} XP"\n  end\nend\n\nclass Student\n  include Describable\n  attr_reader :name\n  attr_accessor :xp\n\n  def initialize(name, xp = 0)\n    @name = name\n    @xp = xp\n  end\nend\n\nada = Student.new("Ada", 750)\nada.xp += 50\nputs ada.summary\n',
            "Ada: 800 XP",
            syntax='class X\n  attr_accessor :value\n  def initialize(value)\n    @value = value\n  end\nend\nmodule M; def helper; end; end\ninclude M',
            real="Rails models include modules for authentication, tagging and soft deletion.",
            mistakes="Using a local variable instead of @variable and losing state; Calling a setter inside a method without self",
            notes="attr_reader gives getters only, attr_writer setters only, attr_accessor both.",
            terms="Instance variable: state stored per object, prefixed with @; Mixin: a module included into a class",
            tasks="""
basic|Simple class|Create a class with initialize setting a name and print it.||Ada|class|Use @name.
basic|Attribute reader|Expose name with attr_reader and print it from outside.||Ada|attr_reader|One line.
intermediate|Setter method|Add attr_accessor for xp, change it and print the new value.||800|attr_accessor|Use +=.
intermediate|Module mixin|Create a module with a greet method and include it in a class.||Hello|module|Use include.
advanced|To string|Add to_s so printing an object shows name and xp.||Ada 750|to_s|Return a string.
""",
            quiz="""
What prefix marks an instance variable?|@;@@;$;: |0|@ holds per-object state.|Variables
How is a module reused?|With include;With extends only;With new;With require|0|include mixes in instance methods.|Modules
""",
        ),
        C(
            "Blocks, Procs and Error Handling", "a",
            "Pass blocks with yield; Store blocks as procs and lambdas; Handle failures with rescue and ensure",
            "A block is code attached to a method call, and yield runs it. Blocks can be captured as Procs or lambdas for reuse, with lambda enforcing argument count. Exceptions are handled with begin/rescue/ensure, and ensure always runs.",
            'def with_timing\n  started = Time.now\n  yield\nensure\n  puts "took #{((Time.now - started) * 1000).round}ms"\nend\n\nsquarer = ->(n) { n * n }\nputs squarer.call(6)\n\nbegin\n  raise ArgumentError, "score too high"\nrescue ArgumentError => error\n  puts "error: #{error.message}"\nensure\n  puts "checked"\nend\n\nwith_timing { puts "work" }\n',
            "36\nerror: score too high\nchecked\nwork\ntook 0ms",
            syntax='def method\n  yield\nend\n->(x) { x * 2 }\nProc.new { |x| x }\nbegin\n  raise "problem"\nrescue => e\n  puts e.message\nensure\n  puts "done"\nend',
            real="A benchmarking helper wraps any block with timing without changing the block itself.",
            mistakes="Returning from a lambda and a proc behaving differently; Forgetting ensure when resources must be released",
            notes="Lambdas check argument counts; procs do not.",
            terms="Block: implicit code passed to a method; Proc: a stored block object",
            tasks="""
basic|Yield a block|Write a method that yields and call it with a block that prints hi.||hi|yield|Use yield inside.
basic|Lambda call|Create a lambda that doubles a number and print the result.||10|lambda|Use ->(n) { }.
intermediate|Rescue an error|Raise an error and rescue it, printing the message.||problem|rescue|Print e.message.
intermediate|Ensure runs|Show that ensure runs even after an error.||done|ensure|Place puts after rescue.
advanced|Timing wrapper|Write a method that times any block with Time.now and prints milliseconds.||took Nms|blocks, Time|Use ensure for the print.
""",
            quiz="""
Which keyword runs a passed block?|yield;call;block;run|0|yield invokes the block.|Blocks
Which always runs?|ensure;rescue;else;retry|0|ensure runs with or without an error.|Cleanup
""",
        ),
    ],
    comment="# ",
)
