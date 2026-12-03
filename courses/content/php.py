from courses.content.base import chapter as C, course

COURSE = course(
    "php", "PHP", "web", "Beginner", "PHP", "#777BB4", 20,
    "Server-side scripting for real web applications.",
    "PHP runs on the server and generates HTML, which is why it still powers most of the web. "
    "This course covers syntax, form handling, sessions and safe database access with PDO — "
    "including the security mistakes that matter most.",
    [
        C(
            "Introduction to PHP", "b",
            "Write and run a PHP file; Understand server-side execution; Print output with echo",
            "PHP is a server-side language: the server runs your code and sends the resulting HTML to the browser. Code lives between <?php and ?> tags, and a file must be processed by a PHP server, not opened directly as a file. echo writes output.",
            '<?php\ndeclare(strict_types=1);\n\n$name = "nerd";\necho "Hello, {$name}!\\n";\necho "PHP runs on the server.";\n',
            "Hello, nerd!\nPHP runs on the server.",
            syntax='<?php\n$name = "value";\necho "text";\nvar_dump($name);\n?>',
            real="WordPress, Laravel applications and millions of small business sites run on PHP.",
            mistakes="Forgetting <?php at the start so the code is sent as text; Leaving a closing ?> and adding whitespace that breaks headers",
            notes="Start the built-in server with php -S 127.0.0.1:8000 in the project folder.",
            terms="Server-side: code that runs on the server, not the browser; echo: the language construct that outputs text",
            tasks="""
basic|Hello PHP|Write a PHP file that echoes Hello, nerd!.||Hello, nerd!|echo|Start with <?php.
basic|Two lines|Echo your name and language on two lines.||Ada\nPHP|echo, \\n|Escape the newline in double quotes.
intermediate|Variables|Create two variables and echo them in one sentence.||Ada learns PHP|interpolation|Use {$var} inside double quotes.
intermediate|Type inspection|Use var_dump on an int, a float and a string.||int(7)|var_dump|One line each.
advanced|Strict types|Add strict_types=1 and explain in a comment what it changes.||No error|declare|It enforces argument types.
""",
            quiz="""
Where does PHP execute?|On the server;In the browser;In CSS;In the database|0|PHP runs server-side.|Runtime
Which construct prints text?|echo;printline;console.log;out|0|echo outputs strings.|Output
""",
        ),
        C(
            "Variables, Strings and Numbers", "b",
            "Declare variables with $; Interpolate strings; Use arithmetic and built-in string functions",
            "PHP variables start with $ and are dynamically typed. Double-quoted strings interpolate variables while single-quoted strings do not. Functions such as strlen, strtoupper and number_format handle common string and number work.",
            '<?php\n$name = "Ada";\n$xp = 750;\n$ratio = 0.75;\n\necho "{$name} has {$xp} XP\\n";\necho strtoupper($name), " ", strlen($name), "\\n";\necho number_format($ratio * 100, 1) . "%\\n";\n',
            "Ada has 750 XP\nADA 3\n75.0%",
            syntax='$name = "Ada";\n$total = 10 + 5;\necho "Value: {$total}";\nstrtoupper($text);\nnumber_format(1234.5, 2);',
            real="A store formats prices with number_format so 1234.5 prints as 1,234.50.",
            mistakes="Forgetting the $ sigil; Expecting variables to interpolate inside single quotes",
            notes="Use === in PHP for strict comparison; == converts types first.",
            terms="Interpolation: inserting variables directly inside double-quoted strings; Concatenation: joining strings with the . operator",
            tasks="""
basic|Declare and echo|Create a name variable and echo Hello, <name>!.||Hello, Ada|variables, echo|Use double quotes for interpolation.
basic|String length|Echo the length of a word.||6|strlen|Pass the string.
intermediate|Uppercase|Convert a name to uppercase and echo it.||ADA|strtoupper|One function call.
intermediate|Price format|Format 1234.5 as 1,234.50.||1,234.50|number_format|Two decimals.
advanced|Strict comparison|Show the difference between 0 == "a" and 0 === "a" in PHP 8.||true false|===|Explain in a comment.
""",
            quiz="""
Which strings interpolate variables?|Double-quoted;Single-quoted;Heredoc only;All strings|0|Only double quotes interpolate.|Strings
Which joins two strings in PHP?|.;+;,;&&|0|The dot concatenates.|Operators
""",
        ),
        C(
            "Control Flow and Arrays", "b",
            "Write if and switch statements; Use indexed and associative arrays; Loop with foreach",
            "PHP supports if/elseif/else and switch, and arrays serve as both lists and maps. Indexed arrays use numeric keys, associative arrays use string keys, and foreach walks values or key-value pairs. Useful helpers include count, array_map and in_array.",
            '<?php\n$scores = [72, 91, 65];\n$student = ["name" => "Ada", "xp" => 750];\n\nforeach ($scores as $score) {\n    if ($score >= 70) {\n        echo "Pass: {$score}\\n";\n    }\n}\n\nforeach ($student as $key => $value) {\n    echo "{$key}: {$value}\\n";\n}\n\necho count($scores), " scores\\n";\n',
            "Pass: 72\nPass: 91\nname: Ada\nxp: 750\n3 scores",
            syntax='if ($x > 0) { } elseif ($x === 0) { } else { }\n$list = [1, 2, 3];\n$map = ["key" => "value"];\nforeach ($map as $k => $v) { }',
            real="A blog index stores posts as associative arrays and loops over them to render cards.",
            mistakes="Using == to compare strings where 0 == \"a\" surprises you; Forgetting that array indexes start at 0",
            notes="count() works on arrays and Countable objects, not strings.",
            terms="Associative array: an array with named string keys; foreach: the loop that iterates arrays",
            tasks="""
basic|Loop numbers|Echo the numbers 1 to 5 separated by spaces.||1 2 3 4 5|for|Use a for loop.
basic|Associative array|Create a student array with name and xp and echo each value.||Ada\n750|associative arrays|Use string keys.
intermediate|Filter scores|Loop a score array and echo only values of 70 or more.||72 91|foreach, if|Nested condition.
intermediate|Sum array|Echo the sum of an array of five numbers.||15|array_sum|One built-in call.
advanced|Word frequency|Count how many times each word appears in a sentence.||a: 2|arrays|Use an associative array.
""",
            quiz="""
Which loop iterates an associative array?|foreach;for only;while;do-while|0|foreach handles keys and values.|Arrays
What is [\"a\" => 1]?|An associative array;A syntax error;A string;An object|0|The arrow maps keys to values.|Arrays
""",
        ),
        C(
            "Functions and Form Handling", "i",
            "Define functions with type hints; Read POST data safely; Escape output to prevent XSS",
            "PHP functions can type-hint parameters and return values. Web forms send data through $_POST or $_GET, which are user-controlled. Validate every value and escape output with htmlspecialchars before echoing it into HTML.",
            '<?php\nfunction scoreLabel(int $score): string {\n    return $score >= 60 ? "pass" : "retry";\n}\n\n$name = trim($_POST["name"] ?? "");\nif ($name === "") {\n    echo "Name is required";\n} else {\n    echo "Hello, " . htmlspecialchars($name, ENT_QUOTES, "UTF-8");\n}\n',
            "Hello, Ada (or Name is required when the field is empty).",
            syntax='function label(int $score): string {\n    return $score >= 60 ? "pass" : "retry";\n}\n$value = $_POST["field"] ?? "";\nhtmlspecialchars($value, ENT_QUOTES, "UTF-8");',
            real="Every login and signup form validates input server-side because browser checks can be bypassed.",
            mistakes="Echoing user input without escaping and allowing script injection; Trusting $_POST values to be the expected type",
            notes="Check $_SERVER['REQUEST_METHOD'] === 'POST' before reading POST data.",
            terms="Superglobal: a built-in array such as $_POST or $_GET; Escaping: converting characters so they display instead of executing",
            tasks="""
basic|Typed function|Write label(int $score): string returning pass or retry.||pass|functions, types|Use a ternary.
basic|Read post value|Read a name from $_POST with a fallback and echo a greeting.||Hello, Ada|$_POST, ??|Use htmlspecialchars.
intermediate|Validate email|Check filter_var($email, FILTER_VALIDATE_EMAIL) and echo valid or invalid.||valid|filter_var|Handle the false return.
intermediate|Escape output|Echo a POST value with htmlspecialchars so HTML is shown as text.||<b>text</b>|htmlspecialchars|Pass ENT_QUOTES.
advanced|Form handler|Build a handler that validates name and score, echoes errors, and only succeeds on POST.||errors shown|validation|Check REQUEST_METHOD first.
""",
            quiz="""
Which superglobal holds POSTed values?|$_POST;$_GET;$_SESSION;$POST|0|POST data arrives in $_POST.|Forms
Why escape output?|To prevent script injection;To make it faster;To validate numbers;To store it|0|Escaping neutralises HTML.|Security
""",
        ),
        C(
            "PDO, Sessions and Security", "a",
            "Query databases with prepared statements; Hash passwords with password_hash; Store login state in sessions",
            "PDO gives a consistent database API and prepared statements separate SQL from data, which prevents injection. Passwords must be hashed with password_hash and verified with password_verify. Sessions keep a logged-in user across requests.",
            '<?php\nsession_start();\n$pdo = new PDO("sqlite:app.db");\n$pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);\n\n$statement = $pdo->prepare("SELECT id, name FROM students WHERE xp >= :min");\n$statement->execute(["min" => 700]);\n\nforeach ($statement as $row) {\n    echo htmlspecialchars($row["name"]), "\\n";\n}\n\n$hash = password_hash("secret123", PASSWORD_DEFAULT);\necho password_verify("secret123", $hash) ? "verified" : "failed";',
            "Ada\nverified",
            syntax='$pdo = new PDO("mysql:host=localhost;dbname=app", $user, $pass);\n$stmt = $pdo->prepare("SELECT * FROM t WHERE id = ?");\n$stmt->execute([$id]);\npassword_hash($password, PASSWORD_DEFAULT);',
            real="Every secure login stores a password hash and checks it with password_verify, never by comparing plain text.",
            mistakes="Concatenating input into SQL; Storing passwords with md5 or sha1; Starting a session after output has been sent",
            notes="Set PDO::ATTR_EMULATE_PREPARES to false for real server-side prepared statements.",
            terms="Prepared statement: SQL with placeholders executed separately from data; Session: server-side state linked to a browser cookie",
            tasks="""
basic|Connect with PDO|Open a SQLite database with PDO and echo connected.||connected|PDO|Wrap in try/catch.
basic|Prepared select|Prepare a SELECT with a :min placeholder and execute it with a value.||rows|prepare, execute|Bind an array of parameters.
intermediate|Insert safely|Insert a row using a prepared statement with two placeholders.||1 row|prepare, execute|Never concatenate values.
intermediate|Hash a password|Hash a password and verify it, echoing verified.||verified|password_hash|Use PASSWORD_DEFAULT.
advanced|Login session|On valid credentials, store the user id in $_SESSION and echo logged in.||logged in|session|Regenerate the session id.
""",
            quiz="""
Why use prepared statements?|They separate data from SQL and prevent injection;They run faster only;They escape HTML;They hash passwords|0|Parameters are never parsed as SQL.|Security
Which function verifies a password hash?|password_verify;password_check;hash_equals;md5|0|It compares against the stored hash.|Passwords
""",
        ),
    ],
    comment="// ",
)
