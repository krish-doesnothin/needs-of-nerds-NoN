from courses.content.base import chapter as C, course

COURSE = course(
    "bash", "Bash and Shell Scripting", "technical", "Beginner", "Sh", "#4EAA25", 14,
    "Automate the command line with confidence.",
    "The shell is the most direct interface to a computer. Bash scripts glue tools together, "
    "automate deployments and process files faster than clicking. This course covers variables, "
    "tests, loops, pipes and safe automation habits.",
    [
        C(
            "Introduction to the Shell", "b",
            "Run commands with arguments; Understand the working directory; Write and execute a script",
            "A shell reads commands, expands arguments and runs programs. The first line of a script, called the shebang, names the interpreter. Scripts are plain text files made executable with chmod +x.",
            '#!/usr/bin/env bash\n\necho "Hello, nerd!"\nprintf "Working in: %s\\n" "$PWD"\npwd\nls -1',
            "Hello, nerd!\nWorking in: /home/nerd/project\n/home/nerd/project",
            syntax='#!/usr/bin/env bash\necho "text"\npwd\nls -la\nchmod +x script.sh\n./script.sh',
            real="Deployment pipelines, backups and log rotation are all shell scripts.",
            mistakes="Forgetting chmod +x and getting permission denied; Using Windows line endings, which break the shebang",
            notes="Run bash script.sh to execute without the executable bit.",
            terms="Shell: the program that interprets command lines; Shebang: the #! line naming the interpreter",
            quiz="""
What is the first line of a script called?|Shebang;Header;Pragma;Import|0|#!/usr/bin/env bash names the interpreter.|Scripts
Which command shows the working directory?|pwd;cd;ls;dir|0|pwd prints the path.|Navigation
""",
        ),
        C(
            "Variables and Quoting", "b",
            "Store values in variables; Quote correctly; Use command substitution and exit codes",
            "Shell variables are strings assigned without spaces around =. Double quotes allow expansion and single quotes prevent it, which matters for filenames with spaces. Command substitution captures output, and $? holds the exit code of the last command.",
            '#!/usr/bin/env bash\nset -euo pipefail\n\nname="Ada Lovelace"\ntoday=$(date +%Y-%m-%d)\ncount=$(ls -1 | wc -l)\n\nprintf "%s started on %s with %s files\\n" "$name" "$today" "$count"\necho "Last exit code: $?"',
            "Ada Lovelace started on 2026-01-15 with 3 files\nLast exit code: 0",
            syntax='name="value"\necho "$name"\necho \'$name literal\'\nresult=$(command)\necho "exit: $?"',
            real="A backup script names archives with the current date using command substitution.",
            mistakes="Leaving spaces around = in an assignment; Using unquoted $file and breaking on spaces in names",
            notes="Always quote variable expansions: \"$var\".",
            terms="Expansion: replacing $var with its value; Exit code: 0 for success, non-zero for failure",
            quiz="""
Which quotes prevent expansion?|Single quotes;Double quotes;Backticks;None|0|Single quotes are literal.|Quoting
What does $? contain?|The last exit code;The current user;The script name;The number of arguments|0|Zero means success.|Exit codes
""",
        ),
        C(
            "Conditionals and Tests", "b",
            "Write if statements; Test files and strings; Combine conditions with && and ||",
            "Bash conditions use test expressions: -f for a file, -d for a directory, -z for an empty string and -eq for numeric equality. The double-bracket form [[ ]] is safer and supports pattern matching. Every command returns an exit code, which if evaluates.",
            '#!/usr/bin/env bash\nset -euo pipefail\n\nfile="report.txt"\nif [[ -f "$file" ]]; then\n  echo "Found $file"\nelif [[ -d "$file" ]]; then\n  echo "$file is a directory"\nelse\n  echo "Missing $file"\nfi\n\nif [[ "$1" == "admin" && -n "$1" ]]; then\n  echo "welcome admin"\nfi',
            "Missing report.txt (or Found report.txt when the file exists).",
            syntax='if [[ condition ]]; then ... fi\n[[ -f file ]]\n[[ -z "$var" ]]\n[[ "$a" -eq 5 ]]\ncommand && echo yes || echo no',
            real="A deployment script refuses to run unless the required config file exists.",
            mistakes="Using = for numeric comparison; Forgetting the spaces inside [[ ]]",
            notes="Use -eq, -lt, -gt for numbers and == for strings.",
            terms="Test expression: a condition evaluated by [[ ]]; Return status: the success or failure of a command",
            quiz="""
Which tests that a file exists?|[[ -f file ]];[[ -e string ]];[[ file == 1 ]];[[ -x text ]]|0|-f tests regular files.|Tests
Which compares numbers?|-eq;==;=;equal|0|Numeric comparison uses -eq.|Operators
""",
        ),
        C(
            "Loops and Functions", "i",
            "Iterate over files and lines; Read input safely; Write reusable functions",
            "for loops iterate over words, globs or ranges, and while read processes input line by line. Functions group commands and receive positional parameters, which makes automation scripts readable and testable.",
            '#!/usr/bin/env bash\nset -euo pipefail\n\ncount_files() {\n  local dir="${1:-.}"\n  find "$dir" -maxdepth 1 -type f | wc -l\n}\n\nfor name in python sql rust; do\n  echo "Course: $name"\ndone\n\nwhile IFS= read -r line; do\n  echo "Read: $line"\ndone < <(printf "one\\ntwo\\n")\n\necho "Files here: $(count_files)"',
            "Course: python\nCourse: sql\nCourse: rust\nRead: one\nRead: two\nFiles here: N",
            syntax='for item in a b c; do ... done\nwhile read -r line; do ... done < file.txt\nf() { local arg="$1"; echo "$arg"; }\nf value',
            real="A log processor reads each line, extracts the error level and counts occurrences.",
            mistakes="Using for to read lines with spaces instead of while read; Forgetting local and leaking variables",
            notes="Always use IFS= read -r line so backslashes and leading spaces survive.",
            terms="Local variable: a variable scoped to a function with local; Read loop: line-by-line input processing",
            quiz="""
Which reads a file line by line?|while read -r line; do ... done < file;for line in file;cat file | while;read file|0|The redirect feeds the loop.|Loops
What does local do?|Limits a variable to the function;Makes it global;Exports it;Deletes it|0|local keeps variables scoped.|Functions
""",
        ),
        C(
            "Pipes, Redirection and Safe Automation", "a",
            "Chain commands with pipes; Redirect stdout and stderr; Use set -euo pipefail and cron",
            "A pipe sends one command's output into the next, and redirection writes to files: > overwrites, >> appends and 2> captures errors. set -euo pipefail makes scripts fail fast on errors, unset variables and broken pipelines, which prevents partial automation.",
            '#!/usr/bin/env bash\nset -euo pipefail\n\nlog="backup.log"\n{\n  echo "Backup started: $(date -Iseconds)"\n  tar -czf "backup-$(date +%F).tar.gz" ./data\n} >> "$log" 2>&1\n\ngrep -c "ERROR" "$log" || true\necho "Done"',
            "Backup runs, output and errors append to backup.log, then Done prints.",
            syntax='command1 | command2\ncommand > out.txt\ncommand >> out.txt\ncommand 2>&1\nset -euo pipefail\nexit 0',
            real="A nightly cron job archives a database, logs the result and alerts on failure.",
            mistakes="Using > in a loop and truncating the file on every iteration; Ignoring failures because set -e is missing",
            notes="With pipefail, a failure in any part of a pipeline fails the pipeline.",
            terms="Pipe: connecting stdout to stdin; Redirection: sending output to a file or descriptor",
            quiz="""
What does >> do?|Appends to a file;Overwrites a file;Reads a file;Deletes a file|0|It appends without truncating.|Redirection
What does set -e do?|Exits on the first error;Ignores errors;Prints commands;Exports variables|0|It fails fast.|Safety
""",
        ),
    ],
    comment="# ",
)
