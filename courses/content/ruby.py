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
            quiz="""
Which keyword runs a passed block?|yield;call;block;run|0|yield invokes the block.|Blocks
Which always runs?|ensure;rescue;else;retry|0|ensure runs with or without an error.|Cleanup
""",
        ),
    ],
    comment="# ",
)
