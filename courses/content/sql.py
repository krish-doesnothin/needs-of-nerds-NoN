from courses.content.base import chapter as C, course

COURSE = course(
    "sql", "SQL", "data", "Beginner", "SQL", "#36D9FF", 16,
    "Ask questions of data with confidence.",
    "SQL is how applications talk to relational databases. This course moves from a first SELECT to "
    "grouping, joins, indexes and transactions, using the schema and queries that power a "
    "learning platform like this one.",
    [
        C(
            "Introduction to Relational Databases", "b",
            "Understand tables, rows and columns; Write a SELECT statement; Use aliases",
            "A relational database stores data in tables made of rows and columns, with a defined type per column. SQL is declarative: you describe the result you want and the database plans the execution. SELECT chooses columns and FROM chooses the table.",
            'CREATE TABLE students (\n  id INTEGER PRIMARY KEY,\n  name TEXT NOT NULL,\n  xp INTEGER DEFAULT 0\n);\n\nINSERT INTO students (name, xp) VALUES (\'Ada\', 750);\n\nSELECT name, xp FROM students;',
            "name | xp\nAda  | 750",
            syntax='SELECT column1, column2\nFROM table_name\nWHERE condition\nORDER BY column;',
            real="Every Django model in this platform becomes a table, and the ORM generates SQL like this.",
            mistakes="Forgetting the semicolon in some clients; Using SELECT * everywhere and transferring columns you do not need",
            notes="SQL keywords are case-insensitive; table and column names depend on the database.",
            terms="Row: one record in a table; Primary key: the column that uniquely identifies a row",
            tasks="""
basic|Select all|Return every column from the students table.||all rows|SELECT *|Use FROM students.
basic|Select columns|Return only name and xp.||two columns|SELECT|List the columns.
intermediate|Alias a column|Return name as student_name.||student_name|AS|Use AS for a readable alias.
intermediate|Insert a row|Insert a student named Grace with 900 XP.||1 row|INSERT|List columns and values.
advanced|Create a table|Create chapters with id, title and order_number.||table created|CREATE TABLE|Choose sensible types.
""",
            quiz="""
Which clause chooses the table?|FROM;WHERE;SELECT;ORDER BY|0|FROM names the source table.|SELECT
What is a primary key?|A unique identifier for a row;Any column;A foreign table;An index name|0|It identifies rows uniquely.|Keys
""",
        ),
        C(
            "Filtering and Sorting", "b",
            "Filter rows with WHERE; Combine conditions with AND and OR; Sort and limit results",
            "WHERE keeps rows that match a condition, using comparison operators, LIKE for patterns, IN for lists and BETWEEN for ranges. ORDER BY sorts the result and LIMIT caps how many rows come back.",
            "SELECT title, xp_reward\nFROM badges\nWHERE xp_reward BETWEEN 10 AND 50\n  AND title LIKE 'First%'\nORDER BY xp_reward DESC\nLIMIT 3;",
            "title           | xp_reward\nFirst chapter   | 25\nFirst quiz      | 20",
            syntax='WHERE column = value\nWHERE column <> value\nWHERE column IN (1, 2)\nWHERE column LIKE \'A%\'\nWHERE column IS NULL\nORDER BY column DESC\nLIMIT 10;',
            real="A course catalogue filters by difficulty, searches titles and paginates results with LIMIT.",
            mistakes="Using = to test for NULL instead of IS NULL; Forgetting that AND binds tighter than OR without parentheses",
            notes="NULL is unknown, so comparisons with NULL are not true; use IS NULL or IS NOT NULL.",
            terms="Predicate: the condition in WHERE; Pattern matching: using LIKE with % wildcards",
            tasks="""
basic|Filter one value|Return students with xp greater than 700.||rows|WHERE|Use >.
basic|Sort results|Return student names ordered by xp descending.||highest first|ORDER BY DESC|Add the direction.
intermediate|Multiple conditions|Return chapters where section is beginner and order_number is below 5.||rows|AND|Quote text values.
intermediate|Pattern search|Return titles starting with Introduction.||rows|LIKE|Use 'Introduction%'.
advanced|Top three|Return the three highest xp values with LIMIT.||3 rows|LIMIT|Sort before limiting.
""",
            quiz="""
Which tests for missing values?|IS NULL;= NULL;== NULL;IS EMPTY|0|NULL needs IS NULL.|NULL
Which clause limits rows returned?|LIMIT;TOP only;WHERE;HAVING|0|LIMIT caps the result size.|Sorting
""",
        ),
        C(
            "Aggregation and Grouping", "b",
            "Summarise with COUNT, SUM, AVG, MIN and MAX; Group rows with GROUP BY; Filter groups with HAVING",
            "Aggregate functions collapse many rows into one value: COUNT counts, SUM adds and AVG averages. GROUP BY creates one result row per group, and HAVING filters those groups after aggregation, unlike WHERE which filters rows first.",
            "SELECT section, COUNT(*) AS chapters, AVG(order_number) AS avg_order\nFROM chapters\nGROUP BY section\nHAVING COUNT(*) >= 3\nORDER BY chapters DESC;",
            "section     | chapters | avg_order\nbeginner    | 12       | 6.5\nintermediate| 12       | 18.5",
            syntax='SELECT category, COUNT(*) AS total\nFROM table\nWHERE condition\nGROUP BY category\nHAVING COUNT(*) > 1\nORDER BY total DESC;',
            real="An admin dashboard counts chapters per section and average quiz scores per course.",
            mistakes="Putting an aggregate in WHERE instead of HAVING; Selecting a non-grouped column without an aggregate",
            notes="Every selected column must either be grouped or wrapped in an aggregate.",
            terms="Aggregate function: a function that summarises many rows; Group: rows sharing the grouped columns",
            tasks="""
basic|Count rows|Count all students.||1|COUNT(*)|Use AS for the label.
basic|Sum a column|Return the total XP of all students.||750|SUM|One aggregate.
intermediate|Count by group|Count chapters per section.||beginner | 3|GROUP BY|Select the grouped column.
intermediate|Average|Return the average percent of quiz attempts.||78|AVG|Round if needed.
advanced|Having filter|Return courses with more than five chapters.||rows|HAVING|Aggregate then filter.
""",
            quiz="""
Which filters groups after aggregation?|HAVING;WHERE;GROUP BY;ORDER BY|0|HAVING works on aggregated results.|Grouping
Which function counts rows?|COUNT;SUM;TOTAL;LEN|0|COUNT counts rows or non-null values.|Aggregates
""",
        ),
        C(
            "Joins and Relationships", "i",
            "Relate tables with keys; Write INNER and LEFT joins; Avoid duplicate rows from bad joins",
            "Relational data is split across tables linked by keys: a chapter has a language_id pointing at a language. JOIN combines rows from two tables on a matching condition. INNER JOIN keeps matches only, while LEFT JOIN keeps every row from the left table.",
            "SELECT l.name AS language, COUNT(c.id) AS chapters\nFROM languages l\nLEFT JOIN chapters c ON c.language_id = l.id\nGROUP BY l.name\nORDER BY chapters DESC;",
            "language | chapters\nPython   | 34\nC        | 7",
            syntax='SELECT a.col, b.col\nFROM a\nINNER JOIN b ON b.a_id = a.id\n\nLEFT JOIN c ON c.a_id = a.id',
            real="Course pages join languages, chapters and quiz attempts to show progress per language.",
            mistakes="Forgetting the join condition, which produces a cross product; Filtering the right table in WHERE and turning a LEFT JOIN into an inner one",
            notes="Always alias tables in multi-table queries to keep columns readable.",
            terms="Foreign key: a column referencing another table's primary key; Left join: keeps unmatched rows from the left table",
            tasks="""
basic|Inner join|Return chapter titles with their language names.||rows|INNER JOIN|Join on language_id.
basic|Count per parent|Count chapters per language.||rows|JOIN, COUNT|Group by language.
intermediate|Left join|List every language with the number of chapters, including zero.||zero rows included|LEFT JOIN|Count the child id.
intermediate|Three tables|Join attempts, students and chapters to show name, chapter and percent.||rows|joins|Match keys carefully.
advanced|Unmatched rows|Find languages with no chapters using LEFT JOIN and IS NULL.||rows|LEFT JOIN, IS NULL|Filter on c.id IS NULL.
""",
            quiz="""
Which join keeps unmatched left rows?|LEFT JOIN;INNER JOIN;CROSS JOIN;SELF JOIN|0|LEFT keeps all left rows.|Joins
What does a foreign key do?|References another table's key;Encrypts values;Sorts rows;Counts rows|0|It links tables.|Keys
""",
        ),
        C(
            "Indexes, Transactions and Subqueries", "a",
            "Speed up lookups with indexes; Group changes in transactions; Use subqueries and CTEs",
            "An index is a data structure that makes filtered lookups fast at the cost of write time and storage. Transactions group statements so they all commit or all roll back, which protects consistency. Subqueries and CTEs break complex questions into readable steps.",
            "BEGIN TRANSACTION;\n\nUPDATE students SET xp = xp + 25 WHERE id = 1;\nINSERT INTO xp_events (student_id, amount) VALUES (1, 25);\n\nCOMMIT;\n\nCREATE INDEX idx_students_xp ON students (xp);\n\nWITH top AS (\n  SELECT student_id, SUM(amount) AS total\n  FROM xp_events\n  GROUP BY student_id\n)\nSELECT s.name, top.total\nFROM students s\nJOIN top ON top.student_id = s.id\nORDER BY top.total DESC;",
            "Commission committed, index created, ranked list returned.",
            syntax='CREATE INDEX idx_name ON table (column);\nBEGIN;\n...\nCOMMIT;  -- or ROLLBACK;\n\nWITH cte AS (SELECT ...)\nSELECT * FROM cte;',
            real="Awarding XP and recording the XP event must happen together, so they share a transaction.",
            mistakes="Indexing every column and slowing writes; Leaving a transaction open and holding locks",
            notes="Indexes help WHERE, JOIN and ORDER BY columns; check the query plan before adding more.",
            terms="Index: a lookup structure that speeds reads; Transaction: an all-or-nothing group of statements",
            tasks="""
basic|Create an index|Create an index on students(xp).||index created|CREATE INDEX|Name it clearly.
basic|Transaction|Wrap two inserts in BEGIN and COMMIT.||committed|BEGIN, COMMIT|Both statements succeed together.
intermediate|Subquery|Return students whose xp is above the average XP.||rows|subquery|Use (SELECT AVG(xp)).
intermediate|CTE|Write a CTE that totals xp per student and select from it.||rows|WITH|Name the CTE.
advanced|Rollback|Start a transaction, update a row, roll it back and verify the value is unchanged.||unchanged|ROLLBACK|Check before and after.
""",
            quiz="""
What does COMMIT do?|Makes transaction changes permanent;Undoes changes;Creates an index;Deletes rows|0|COMMIT persists the work.|Transactions
Which makes filtered reads faster?|An index;A view;A trigger;A comment|0|Indexes speed lookups.|Performance
""",
        ),
    ],
    comment="-- ",
)
