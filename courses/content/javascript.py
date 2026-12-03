from courses.content.base import chapter as C, course

COURSE = course(
    "javascript", "JavaScript", "web", "Beginner", "JS", "#F7DF1E", 26,
    "Make web pages interactive, in the browser and beyond.",
    "JavaScript is the only language every browser runs. This course covers the fundamentals, "
    "array and object work, the DOM, events and modern async patterns. Note that the Needs Of "
    "Nerds interface itself is built without JavaScript — this course teaches the language, "
    "not a dependency of the platform.",
    [
        C(
            "Introduction to JavaScript", "b",
            "Run JavaScript in a browser console; Add a script to a page; Print values with console.log",
            "JavaScript is a dynamic language that runs inside browsers and on servers through Node.js. Modern JavaScript uses let and const instead of var for clearer scoping. console.log prints values for debugging and is the fastest way to experiment.",
            '<!DOCTYPE html>\n<html lang="en">\n<head><title>JS</title></head>\n<body>\n  <h1>Hello</h1>\n  <script>\n    let message = "Hello, nerd!";\n    console.log(message);\n  </script>\n</body>\n</html>',
            "Hello, nerd! in the browser console.",
            syntax='let count = 0;\nconst name = "Ada";\nconsole.log(name);\nalert("text");',
            real="Every interactive site — from map zooming to form validation — uses JavaScript in the browser.",
            mistakes="Using a variable before declaration with let; Putting a script in head without defer and querying elements too early",
            notes="Place scripts at the end of body, or use type=\"module\" which defers by default.",
            terms="Runtime: the environment that executes code, such as a browser; const: a binding that cannot be reassigned",
            tasks="""
basic|Console greeting|Log Hello, nerd! to the console.||Hello, nerd!|console.log|Open devtools console.
basic|Two constants|Declare two constants and log them on one line.||Ada Python|const, console.log|Separate arguments with commas.
intermediate|Script in page|Add a script tag to an HTML page that logs the page title.||Title logged|script|Use document.title.
intermediate|Template literal|Log a greeting using a template literal and a variable.||Hello Ada|template literals|Use backticks.
advanced|Strict mode|Enable strict mode at the top of a script and explain in a comment what it changes.||No errors|"use strict"|It disallows undeclared variables.
""",
            quiz="""
Which keyword creates a constant?|const;let;var;fixed|0|const cannot be reassigned.|Declarations
Where does console.log output appear?|The browser console;The page body;A popup;The title|0|Devtools shows it.|Debugging
""",
        ),
        C(
            "Variables, Types and Operators", "b",
            "Use let and const correctly; Understand primitive types; Compare with === instead of ==",
            "JavaScript has strings, numbers, booleans, undefined, null, symbols and bigint as primitives, plus objects and arrays. let allows reassignment while const prevents it. The triple equals === compares value and type without coercing, which avoids surprising bugs.",
            'const name = "Ada";\nlet xp = 750;\nconst ratio = 0.75;\nconst ready = true;\n\nconsole.log(`"5" == 5 is ${"5" == 5}`);\nconsole.log(`"5" === 5 is ${"5" === 5}`);\nxp += 50;\nconsole.log(name, xp, ratio, ready);',
            '"5" == 5 is true\n"5" === 5 is false\nAda 800 0.75 true',
            syntax='const name = "text";\nlet count = 0;\ntypeof value;\nNumber("42");\nString(42);',
            real="Form input arrives as a string, so converting with Number() before arithmetic prevents concatenation bugs.",
            mistakes="Using == and triggering type coercion; Reassigning a const and getting a TypeError",
            notes="typeof null returns \"object\" — a historical quirk to remember.",
            terms="Coercion: automatic type conversion; Primitive: a non-object value such as a number or string",
            tasks="""
basic|Declare and log|Declare a const name and a let age, then log both.||Ada 25|let, const|Use a template literal.
basic|Type check|Log typeof for a string, a number and a boolean.||string number boolean|typeof|Three logs.
intermediate|Coercion demo|Show that "5" + 1 is "51" while "5" - 1 is 4.||51\n4|coercion|Use console.log twice.
intermediate|Numeric conversion|Read a numeric string, convert it with Number and add 10.||42|Number()|Log the result.
advanced|Strict equality table|Log comparisons of 0, "", null and undefined against false.||several booleans|===|Explain each result in comments.
""",
            quiz="""
Which compares value and type?|===;==;=;!=|0|Triple equals avoids coercion.|Equality
What is typeof null?|"object";"null";"undefined";"number"|0|A historical JavaScript quirk.|Types
""",
        ),
        C(
            "Functions and Scope", "b",
            "Write function declarations and arrow functions; Understand block scope; Use closures for private state",
            "Functions package logic and can be passed around as values. Arrow functions inherit this and are concise for callbacks. let and const are block scoped, so a variable created inside a block does not leak out — and closures let a function remember that scope.",
            'function add(a, b) {\n  return a + b;\n}\n\nconst double = (n) => n * 2;\n\nfunction counter() {\n  let count = 0;\n  return () => ++count;\n}\n\nconst next = counter();\nconsole.log(add(2, 3), double(4), next(), next());',
            "5 8 1 2",
            syntax='function name(a, b) { return a + b; }\nconst fn = (n) => n * 2;\nconst make = () => { let x = 0; return () => ++x; };',
            real="Event handlers and array callbacks are arrow functions, and closures power debounce and rate limits.",
            mistakes="Using this inside a normal callback and losing context; Forgetting that a block-scoped let is not visible outside",
            notes="Default parameters (function f(a = 1)) keep call sites simple.",
            terms="Closure: a function plus the scope it captured; Block scope: visibility limited to the enclosing braces",
            tasks="""
basic|Add function|Write a function that returns the sum of two numbers.||9|functions|Return, do not log, inside.
basic|Arrow double|Write an arrow function that doubles a number and log double(4).||8|arrow functions|Use concise body syntax.
intermediate|Default parameter|Write greet(name = "nerd") and log it with and without an argument.||Hello nerd\nHello Ada|default parameters|Put the default in the signature.
intermediate|Closure counter|Create a counter function returning increment and decrement callbacks.||1 0|closures|Share one let variable.
advanced|Callback map|Pass an arrow function to Array.map to square three numbers.||[1, 4, 9]|map, arrow|map returns a new array.
""",
            quiz="""
What does a closure capture?|Variables from its defining scope;Only global variables;The DOM;Nothing|0|It keeps the scope alive.|Closures
Which function type inherits this?|Arrow functions;Declarations only;Callbacks;Constructors|0|Arrow functions do not bind their own this.|Functions
""",
        ),
        C(
            "Arrays and Objects", "i",
            "Transform arrays with map, filter and reduce; Build and destructure objects; Use spread and optional chaining",
            "Arrays ship with iteration methods that describe intent: map transforms, filter keeps matches and reduce accumulates. Objects group named values, and destructuring pulls them out cleanly. Spread copies structures, while optional chaining avoids errors on missing properties.",
            'const scores = [72, 91, 65, 88];\nconst passing = scores.filter((s) => s >= 70);\nconst curved = passing.map((s) => s + 5);\nconst total = scores.reduce((sum, s) => sum + s, 0);\n\nconst student = { name: "Ada", xp: 750, courses: ["Python"] };\nconst { name, xp } = student;\nconsole.log(passing, curved, total, name, xp, student.profile?.level);',
            "[72, 91, 88] [77, 96, 93] 316 Ada 750 undefined",
            syntax='items.map(fn)\nitems.filter(fn)\nitems.reduce((acc, item) => acc + item, 0)\nconst { a, b } = obj;\nconst copy = { ...obj, extra: true };\nobj?.nested?.value',
            real="A dashboard transforms API rows into chart data with map and filter instead of manual loops.",
            mistakes="Forgetting the initial value in reduce and crashing on an empty array; Mutating an array while iterating it",
            notes="map and filter return new arrays; sort mutates the original, so copy it first.",
            terms="Reducer: a function that folds an array into one value; Destructuring: extracting values into variables",
            tasks="""
basic|Map squares|Use map to square an array of three numbers.||[1, 4, 9]|map|Return a new array.
basic|Filter passing|Keep scores of 60 or more with filter.||[72, 91]|filter|Use an arrow predicate.
intermediate|Reduce total|Sum an array of prices with reduce.||37.5|reduce|Pass an initial value of 0.
intermediate|Destructure object|Destructure name and xp from an object and log both.||Ada 750|destructuring|Use const { }.
advanced|Object transform|Turn an array of names into objects with name and length keys.||[{name:"Ada",length:3}]|map, objects|Return object literals.
""",
            quiz="""
Which method keeps matching items?|filter;map;reduce;find|0|filter returns a new array of matches.|Arrays
What does optional chaining prevent?|Errors on missing properties;Type errors only;Async errors;Syntax errors|0|It short-circuits to undefined.|Objects
""",
        ),
        C(
            "The DOM and Events", "i",
            "Select elements with querySelector; Change content and classes; Listen for events and prevent default",
            "The browser exposes the page as the Document Object Model. querySelector finds elements with CSS selectors, and you can update text, attributes and classes. addEventListener attaches behaviour, and event.preventDefault stops the browser's default action.",
            'const button = document.querySelector("#save");\nconst status = document.querySelector("#status");\n\nbutton.addEventListener("click", (event) => {\n  event.preventDefault();\n  status.textContent = "Saved!";\n  status.classList.add("success");\n});\n\nconsole.log(document.querySelectorAll(".card").length);',
            "Clicking Save shows Saved! and adds the success class.",
            syntax='document.querySelector("#id")\ndocument.querySelectorAll(".item")\nel.textContent = "text";\nel.classList.toggle("active");\nel.addEventListener("click", handler);',
            real="Accordions, modals and live search results are all DOM updates driven by events.",
            mistakes="Running the script before the elements exist; Using innerHTML with untrusted text and risking XSS",
            notes="Prefer textContent over innerHTML when inserting user-supplied data.",
            terms="DOM: the in-memory tree of page elements; Event listener: a function called when an event fires",
            tasks="""
basic|Change text|Select an element by id and change its textContent.||Updated|querySelector|Give the element an id.
basic|Add a class|Select a paragraph and add a highlight class on click.||Highlighted|classList|Use addEventListener.
intermediate|Count cards|Log how many elements match .card on the page.||3|querySelectorAll|Use .length.
intermediate|Form guard|Read a form submit event, prevent default and log the input value.||Value logged|submit, preventDefault|Select the input inside handler.
advanced|Toggle theme|Toggle a dark class on body when a button is clicked.||Toggles|classList.toggle|Attach one listener.
""",
            quiz="""
Which method finds the first matching element?|querySelector;querySelectorAll;getElement;findElement|0|It returns the first match.|DOM
Which property inserts text safely?|textContent;innerHTML;outerHTML;document.write|0|textContent escapes markup.|Security
""",
        ),
        C(
            "Async JavaScript and Modules", "a",
            "Understand the event loop; Use promises and async/await; Split code with ES modules",
            "JavaScript runs on a single thread with an event loop, so slow work must not block it. Promises represent a future value; async/await makes promise chains readable. ES modules split code into files with import and export.",
            'async function loadProfile(id) {\n  try {\n    const response = await fetch(`/api/students/${id}`);\n    if (!response.ok) throw new Error("Request failed");\n    const data = await response.json();\n    return data.name;\n  } catch (error) {\n    console.error("Could not load profile:", error.message);\n    return null;\n  }\n}\n\nloadProfile(1).then(console.log);',
            "The student's name is logged, or null with an error message if the request fails.",
            syntax='const data = await fetch(url).then((r) => r.json());\nPromise.all([p1, p2]);\ntry { await work(); } catch (e) { }\n\nimport { name } from "./module.js";\nexport const value = 1;',
            real="A dashboard fetches several API endpoints with Promise.all and renders once all data arrives.",
            mistakes="Forgetting await and working with a pending promise; Leaves an unhandled rejection because nothing catches the error",
            notes="Mark a function async to use await, and always handle rejection paths.",
            terms="Promise: an object representing a future result; Event loop: the mechanism that schedules queued callbacks",
            tasks="""
basic|Resolved promise|Create a promise that resolves with 42 and log the value with .then.||42|Promise|Call new Promise((resolve) => ...).
basic|Async function|Write an async function returning a greeting and log it.||Hello|async|Returns a promise.
intermediate|Delay|Write a sleep(ms) helper using setTimeout inside a promise and await it.||done after 100ms|setTimeout, Promise|Resolve after the timeout.
intermediate|Error handling|Await a function that rejects and catch the error, logging its message.||failed|try/catch|Throw inside async.
advanced|Parallel fetch|Fetch two URLs with Promise.all and log both results.||both results|Promise.all|Await the array.
""",
            quiz="""
What does await do?|Pauses the async function until the promise settles;Blocks the whole browser;Creates a new thread;Starts a promise|0|Only the async function pauses.|Async
How are modules shared?|export and import;require only;global variables;window|0|ES modules use export/import.|Modules
""",
        ),
    ],
    comment="// ",
)
