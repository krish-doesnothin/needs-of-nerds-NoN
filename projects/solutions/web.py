"""Source-code solutions for HTML, CSS, JavaScript, TypeScript and PHP projects."""

SOLUTIONS = {}

SOLUTIONS[("HTML", "Recipe Page")] = '''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Simple Pasta</title>
</head>
<body>
  <header><h1>Simple Pasta</h1></header>
  <main>
    <section>
      <h2>Ingredients</h2>
      <ul>
        <li>200 g pasta</li>
        <li>2 tomatoes</li>
        <li>Salt</li>
      </ul>
    </section>
    <section>
      <h2>Steps</h2>
      <ol>
        <li>Boil the pasta.</li>
        <li>Cook the tomatoes.</li>
        <li>Mix and serve.</li>
      </ol>
    </section>
    <section>
      <h2>Nutrition</h2>
      <table>
        <caption>Per serving</caption>
        <thead>
          <tr><th scope="col">Nutrient</th><th scope="col">Amount</th></tr>
        </thead>
        <tbody>
          <tr><th scope="row">Calories</th><td>420</td></tr>
        </tbody>
      </table>
    </section>
  </main>
</body>
</html>'''

SOLUTIONS[("HTML", "Multi-page Portfolio")] = '''<nav>
  <a href="index.html">Home</a>
  <a href="projects.html">Projects</a>
  <a href="contact.html">Contact</a>
</nav>

<main>
  <h1>Contact me</h1>
  <form action="/contact" method="post">
    <label for="name">Name</label>
    <input id="name" name="name" required>

    <label for="email">Email</label>
    <input id="email" name="email" type="email" required>

    <label for="message">Message</label>
    <textarea id="message" name="message" required></textarea>

    <button type="submit">Send</button>
  </form>
</main>'''

SOLUTIONS[("HTML", "Event Registration Form")] = '''<form action="/register" method="post">
  <fieldset>
    <legend>Your details</legend>

    <label for="email">Email</label>
    <input id="email" name="email" type="email" required>

    <label for="date">Date</label>
    <input id="date" name="date" type="date" required>

    <label for="guests">Guests</label>
    <input id="guests" name="guests" type="number" min="1" max="6" required>

    <label for="phone">Phone</label>
    <input id="phone" name="phone" type="tel" pattern="[0-9]{10}" required>
  </fieldset>
  <button type="submit">Register</button>
</form>'''

SOLUTIONS[("HTML", "Product Listing Page")] = '''<section class="products">
  <figure>
    <img src="chair.jpg" alt="Wooden chair with a grey cushion">
    <figcaption>Oak Chair — $89</figcaption>
  </figure>
  <figure>
    <img src="lamp.jpg" alt="White desk lamp with a round base">
    <figcaption>Desk Lamp — $45</figcaption>
  </figure>
</section>'''

SOLUTIONS[("CSS", "Responsive Navbar")] = '''.navbar {
  display: flex;
  gap: 20px;
  align-items: center;
  padding: 16px;
}

.navbar a {
  color: #fff;
  text-decoration: none;
}

.navbar a:hover,
.navbar a:focus {
  color: #36D9FF;
}

@media (max-width: 640px) {
  .navbar {
    flex-direction: column;
    align-items: flex-start;
  }
}'''

SOLUTIONS[("CSS", "CSS Grid Magazine Layout")] = '''.magazine {
  display: grid;
  grid-template-areas:
    "feature feature"
    "side1 side2";
  gap: 16px;
}

.feature { grid-area: feature; }
.side1 { grid-area: side1; }
.side2 { grid-area: side2; }

@media (max-width: 700px) {
  .magazine {
    grid-template-areas: "feature" "side1" "side2";
    grid-template-columns: 1fr;
  }
}'''

SOLUTIONS[("CSS", "Theme Switcher")] = ''':root {
  --bg: #ffffff;
  --text: #111111;
}

:root.dark {
  --bg: #070817;
  --text: #ffffff;
}

body {
  background: var(--bg);
  color: var(--text);
  transition: background .3s, color .3s;
}

@media (prefers-color-scheme: dark) {
  :root {
    --bg: #070817;
    --text: #ffffff;
  }
}'''

SOLUTIONS[("CSS", "Card Hover Animations")] = '''.card {
  transition: transform .3s, box-shadow .3s;
}

.card:hover {
  transform: translateY(-6px);
  box-shadow: 0 20px 40px rgba(0, 0, 0, .3);
}

.card .icon {
  animation: spin 2s linear infinite;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

@media (prefers-reduced-motion: reduce) {
  .card,
  .card .icon {
    animation: none;
    transition: none;
    transform: none;
  }
}'''

SOLUTIONS[("JavaScript", "Todo App with Local State")] = '''const KEY = "todos";
let todos = JSON.parse(localStorage.getItem(KEY) || "[]");
const list = document.querySelector("#list");

function render() {
  list.innerHTML = "";
  todos.forEach((todo, index) => {
    const item = document.createElement("li");
    item.textContent = todo.text;
    if (todo.done) item.classList.add("done");
    item.addEventListener("click", () => {
      todos[index].done = !todos[index].done;
      save();
    });
    list.append(item);
  });
}

function save() {
  localStorage.setItem(KEY, JSON.stringify(todos));
  render();
}

document.querySelector("#add").addEventListener("click", () => {
  const input = document.querySelector("#todo");
  if (input.value.trim()) {
    todos.push({ text: input.value.trim(), done: false });
    input.value = "";
    save();
  }
});

render();'''

SOLUTIONS[("JavaScript", "Quiz Game")] = '''const questions = [
  { text: "2 + 2 = ?", choices: [3, 4, 5], answer: 4 },
  { text: "Capital of France?", choices: ["Paris", "Rome"], answer: "Paris" }
];
let index = 0;
let score = 0;
const box = document.querySelector("#quiz");

function show() {
  if (index >= questions.length) {
    box.textContent = `Score: ${score}/${questions.length}`;
    return;
  }
  const question = questions[index];
  box.innerHTML = `<h3>${question.text}</h3>`;
  question.choices.forEach(choice => {
    const button = document.createElement("button");
    button.textContent = choice;
    button.onclick = () => {
      if (choice === question.answer) score++;
      index++;
      show();
    };
    box.append(button);
  });
}

show();'''

SOLUTIONS[("JavaScript", "Image Carousel")] = '''const slides = document.querySelectorAll(".slide");
let current = 0;
let timer;

function show(next) {
  slides[current].classList.remove("active");
  current = (next + slides.length) % slides.length;
  slides[current].classList.add("active");
}

function start() {
  timer = setInterval(() => show(current + 1), 4000);
}

function stop() {
  clearInterval(timer);
}

document.querySelector("#next").onclick = () => show(current + 1);
document.querySelector("#prev").onclick = () => show(current - 1);
document.querySelector(".carousel").onmouseenter = stop;
document.querySelector(".carousel").onmouseleave = start;
start();'''

SOLUTIONS[("JavaScript", "Debounced Search")] = '''function debounce(fn, wait) {
  let id;
  return (...args) => {
    clearTimeout(id);
    id = setTimeout(() => fn(...args), wait);
  };
}

const names = ["Alice", "Bob", "Charlie", "David"];
const input = document.querySelector("#search");
const results = document.querySelector("#results");

const search = debounce(() => {
  const query = input.value.toLowerCase();
  results.innerHTML = "";
  names
    .filter(name => name.toLowerCase().includes(query))
    .forEach(name => {
      const item = document.createElement("li");
      item.textContent = name;
      results.append(item);
    });
}, 300);

input.addEventListener("input", search);'''

SOLUTIONS[("TypeScript", "Typed Shopping Cart")] = '''type Discount =
  | { kind: "percent"; value: number }
  | { kind: "fixed"; value: number };

interface Product {
  name: string;
  price: number;
}

class Cart {
  private items: Product[] = [];

  add(product: Product): void {
    this.items.push(product);
  }

  total(discount?: Discount): number {
    const sum = this.items.reduce((total, product) => total + product.price, 0);
    if (!discount) return sum;
    return discount.kind === "percent"
      ? sum * (1 - discount.value / 100)
      : Math.max(0, sum - discount.value);
  }
}'''

SOLUTIONS[("TypeScript", "Generic Event Bus")] = '''type Events = {
  "user logged in": { id: number; name: string };
  "cart updated": { count: number };
};

type Handler<K extends keyof Events> = (data: Events[K]) => void;

class EventBus {
  private handlers: { [K in keyof Events]?: Handler<K>[] } = {};

  on<K extends keyof Events>(name: K, handler: Handler<K>): void {
    (this.handlers[name] ??= [] as Handler<K>[]).push(handler);
  }

  emit<K extends keyof Events>(name: K, data: Events[K]): void {
    this.handlers[name]?.forEach(handler => handler(data));
  }

  off<K extends keyof Events>(name: K, handler: Handler<K>): void {
    this.handlers[name] = this.handlers[name]?.filter(item => item !== handler);
  }
}'''

SOLUTIONS[("TypeScript", "API Response Validator")] = '''interface User {
  name: string;
  age: number;
}

function isUser(data: unknown): data is User {
  if (typeof data !== "object" || data === null) return false;
  const value = data as Record<string, unknown>;
  return typeof value.name === "string" && typeof value.age === "number";
}

function parseUser(data: unknown): User {
  if (!isUser(data)) {
    throw new Error("invalid user: name and age are required");
  }
  return data;
}'''

SOLUTIONS[("TypeScript", "State Machine for a Traffic Light")] = '''type State = "green" | "yellow" | "red";

const transitions: Record<State, State> = {
  green: "yellow",
  yellow: "red",
  red: "green"
};

function next(state: State): State {
  return transitions[state];
}'''

SOLUTIONS[("PHP", "Blog Post Manager")] = '''<?php
$pdo = new PDO("mysql:host=localhost;dbname=blog", "user", "pass");
$pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);

if ($_SERVER["REQUEST_METHOD"] === "POST") {
    $title = trim($_POST["title"] ?? "");
    $body = trim($_POST["body"] ?? "");
    if ($title !== "" && $body !== "") {
        $stmt = $pdo->prepare("INSERT INTO posts (title, body) VALUES (?, ?)");
        $stmt->execute([$title, $body]);
    }
}

$posts = $pdo->query("SELECT title, body FROM posts ORDER BY id DESC")->fetchAll();
foreach ($posts as $post) {
    echo "<h2>" . htmlspecialchars($post["title"]) . "</h2>";
    echo "<p>" . htmlspecialchars($post["body"]) . "</p>";
}'''

SOLUTIONS[("PHP", "Simple MVC Router")] = '''<?php
class Router
{
    private array $routes = [];

    public function add(string $method, string $path, callable $handler): void
    {
        $this->routes[] = [$method, $path, $handler];
    }

    public function dispatch(string $method, string $uri): void
    {
        foreach ($this->routes as [$verb, $path, $handler]) {
            $pattern = "#^" . preg_replace("#:(\\w+)#", "(?P<$1>[^/]+)", $path) . "$#";
            if ($verb === $method && preg_match($pattern, $uri, $matches)) {
                $handler($matches);
                return;
            }
        }
        http_response_code(404);
        echo "Not Found";
    }
}'''

SOLUTIONS[("PHP", "User Login System")] = '''<?php
session_start();
$pdo = new PDO("mysql:host=localhost;dbname=app", "user", "pass");

function csrf_token(): string
{
    return $_SESSION["csrf"] ??= bin2hex(random_bytes(32));
}

if ($_SERVER["REQUEST_METHOD"] === "POST") {
    if (!hash_equals($_SESSION["csrf"] ?? "", $_POST["csrf"] ?? "")) {
        exit("Invalid CSRF token");
    }

    $stmt = $pdo->prepare("SELECT id, password FROM users WHERE email = ?");
    $stmt->execute([$_POST["email"]]);
    $user = $stmt->fetch();

    if ($user && password_verify($_POST["password"], $user["password"])) {
        session_regenerate_id(true);
        $_SESSION["user_id"] = $user["id"];
    }
}'''

SOLUTIONS[("PHP", "Image Uploader")] = '''<?php
if ($_SERVER["REQUEST_METHOD"] === "POST" && isset($_FILES["image"])) {
    $file = $_FILES["image"];

    if ($file["error"] !== UPLOAD_ERR_OK) {
        exit("Upload failed");
    }
    if ($file["size"] > 2 * 1024 * 1024) {
        exit("File too large");
    }

    $finfo = new finfo(FILEINFO_MIME_TYPE);
    $type = $finfo->file($file["tmp_name"]);
    if (!in_array($type, ["image/jpeg", "image/png"], true)) {
        exit("Not an image");
    }

    $name = bin2hex(random_bytes(16)) . ($type === "image/png" ? ".png" : ".jpg");
    move_uploaded_file($file["tmp_name"], __DIR__ . "/storage/" . $name);
}'''
