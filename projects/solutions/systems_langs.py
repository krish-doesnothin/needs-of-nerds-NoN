"""Source-code solutions for Python, C, C++, Java and C# projects."""

SOLUTIONS = {}

SOLUTIONS[("Python", "Expense Splitter")] = '''import csv
from collections import defaultdict

balances = defaultdict(float)
with open("expenses.csv", newline="") as f:
    for row in csv.DictReader(f):
        balances[row["payer"]] += float(row["amount"])

people = list(balances)
average = sum(balances.values()) / len(people)
for name in people:
    balances[name] -= average

debtors = [(n, -v) for n, v in balances.items() if v < -0.01]
creditors = [(n, v) for n, v in balances.items() if v > 0.01]
for debtor, debt in debtors:
    for i, (creditor, credit) in enumerate(creditors):
        pay = min(debt, credit)
        if pay < 0.01:
            continue
        print(f"{debtor} pays {creditor} {pay:.2f}")
        debt -= pay
        creditors[i] = (creditor, credit - pay)'''

SOLUTIONS[("Python", "Log File Analyzer")] = '''import re
from collections import Counter

pattern = re.compile(r'(\\S+) .*?\\[(.+?)\\] ".*?" (\\d{3})')
visitors, status, hours = Counter(), Counter(), Counter()
with open("access.log") as f:
    for line in f:
        match = pattern.search(line)
        if not match:
            continue
        ip, time_text, code = match.groups()
        visitors[ip] += 1
        status[code] += 1
        hours[time_text.split(":")[1]] += 1

print("Top visitors:", visitors.most_common(5))
print("Status codes:", dict(status))
print("Busiest hour:", hours.most_common(1))'''

SOLUTIONS[("Python", "Habit Tracker API")] = '''from datetime import date, timedelta

from flask import Flask, jsonify, request

app = Flask(__name__)
habits = {}


@app.post("/habits")
def create():
    habit_id = str(len(habits) + 1)
    habits[habit_id] = {"name": request.json["name"], "days": set()}
    return jsonify(id=habit_id), 201


@app.post("/habits/<habit_id>/done")
def done(habit_id):
    day = request.json.get("date", str(date.today()))
    habits[habit_id]["days"].add(day)
    return jsonify(ok=True)


def streak(days):
    ordered = sorted(date.fromisoformat(day) for day in days)
    best = run = 1 if ordered else 0
    for before, after in zip(ordered, ordered[1:]):
        run = run + 1 if after - before == timedelta(days=1) else 1
        best = max(best, run)
    return best


@app.get("/habits/<habit_id>")
def show(habit_id):
    days = habits[habit_id]["days"]
    return jsonify(name=habits[habit_id]["name"], streak=streak(days))'''

SOLUTIONS[("Python", "Markov Text Generator")] = '''import random
import sys
from collections import defaultdict

words = open("book.txt").read().split()
model = defaultdict(list)
for current, following in zip(words, words[1:]):
    model[current].append(following)

start = sys.argv[1] if len(sys.argv) > 1 else random.choice(words)
count = int(sys.argv[2]) if len(sys.argv) > 2 else 50

output = [start]
for _ in range(count):
    output.append(random.choice(model[output[-1]]))
print(" ".join(output))'''

SOLUTIONS[("C", "Bank Account Ledger")] = '''#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct { char name[40]; int number; double balance; } Account;

static Account *accounts = NULL;
static size_t count = 0, capacity = 0;

void add_account(const char *name, int number, double balance) {
    if (count == capacity) {
        capacity = capacity ? capacity * 2 : 4;
        accounts = realloc(accounts, capacity * sizeof *accounts);
    }
    strncpy(accounts[count].name, name, 39);
    accounts[count].number = number;
    accounts[count].balance = balance;
    count++;
}

Account *find(int number) {
    for (size_t i = 0; i < count; i++)
        if (accounts[i].number == number) return &accounts[i];
    return NULL;
}

int withdraw(int number, double amount) {
    Account *account = find(number);
    if (!account || account->balance - amount < 0) return 0;
    account->balance -= amount;
    return 1;
}

int transfer(int from, int to, double amount) {
    if (!withdraw(from, amount)) return 0;
    find(to)->balance += amount;
    return 1;
}

void save(const char *path) {
    FILE *file = fopen(path, "wb");
    fwrite(&count, sizeof count, 1, file);
    fwrite(accounts, sizeof *accounts, count, file);
    fclose(file);
}'''

SOLUTIONS[("C", "Memory Pool Allocator")] = '''#include <stdio.h>
#include <stdlib.h>

#define PIECES 64
#define SIZE 64

typedef struct { unsigned char data[SIZE]; int free; } Piece;

static Piece pool[PIECES];

void pool_init(void) {
    for (int i = 0; i < PIECES; i++) pool[i].free = 1;
}

void *pool_alloc(void) {
    for (int i = 0; i < PIECES; i++)
        if (pool[i].free) {
            pool[i].free = 0;
            return pool[i].data;
        }
    return NULL;
}

int pool_free(void *pointer) {
    for (int i = 0; i < PIECES; i++) {
        if (pool[i].data == pointer) {
            if (pool[i].free) return 0;  /* double free */
            pool[i].free = 1;
            return 1;
        }
    }
    return 0;
}'''

SOLUTIONS[("C", "Text Search Tool")] = '''#include <stdio.h>
#include <string.h>
#include <strings.h>

static int contains(const char *line, const char *word, int ignore_case) {
    if (!ignore_case) return strstr(line, word) != NULL;
    size_t length = strlen(word);
    for (const char *cursor = line; *cursor; cursor++)
        if (strncasecmp(cursor, word, length) == 0) return 1;
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "usage: search FILE WORD [-i]\\n");
        return 1;
    }
    int ignore_case = argc > 3 && strcmp(argv[3], "-i") == 0;
    FILE *file = fopen(argv[1], "r");
    if (!file) { perror("open"); return 1; }

    char line[4096];
    int number = 0;
    while (fgets(line, sizeof line, file))
        if (contains(line, argv[2], ignore_case))
            printf("%d: %s", ++number, line);
    fclose(file);
    return 0;
}'''

SOLUTIONS[("C", "Maze Solver")] = '''#include <stdio.h>
#include <string.h>

#define N 20
static char grid[N][N + 1];
static int dist[N][N];
static int queue_x[N * N], queue_y[N * N];

int main(void) {
    int rows = 0;
    while (rows < N && fgets(grid[rows], N + 1, stdin)) rows++;

    int start_x = 0, start_y = 0, end_x = 0, end_y = 0;
    for (int y = 0; y < rows; y++)
        for (int x = 0; grid[y][x]; x++) {
            if (grid[y][x] == 'S') { start_x = x; start_y = y; }
            if (grid[y][x] == 'E') { end_x = x; end_y = y; }
        }

    memset(dist, -1, sizeof dist);
    int head = 0, tail = 0;
    queue_x[tail] = start_x;
    queue_y[tail++] = start_y;
    dist[start_y][start_x] = 0;

    int dx[] = {1, -1, 0, 0}, dy[] = {0, 0, 1, -1};
    while (head < tail) {
        int x = queue_x[head], y = queue_y[head++];
        for (int d = 0; d < 4; d++) {
            int nx = x + dx[d], ny = y + dy[d];
            if (nx < 0 || ny < 0 || ny >= rows || grid[ny][nx] == '#') continue;
            if (dist[ny][nx] != -1) continue;
            dist[ny][nx] = dist[y][x] + 1;
            if (nx == end_x && ny == end_y) {
                printf("Shortest path: %d steps\\n", dist[ny][nx]);
                return 0;
            }
            queue_x[tail] = nx;
            queue_y[tail++] = ny;
        }
    }
    puts("No path found");
    return 0;
}'''

SOLUTIONS[("C++", "Inventory Manager")] = '''#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

struct Item {
    std::string name;
    double price;
    int quantity;

    Item(std::string item_name, double item_price, int item_quantity)
        : name(std::move(item_name)), price(item_price), quantity(item_quantity) {
        if (item_quantity < 0) throw std::invalid_argument("quantity cannot be negative");
    }

    void sell(int amount) {
        if (amount > quantity) throw std::runtime_error("not enough stock");
        quantity -= amount;
    }
};

int main() {
    std::vector<Item> items{{"Pen", 1.5, 10}, {"Book", 12.0, 3}};
    try {
        items[1].sell(5);
    } catch (const std::exception &error) {
        std::cerr << "Error: " << error.what() << "\\n";
    }
    for (const auto &item : items)
        if (item.quantity < 5) std::cout << item.name << " is low\\n";
}'''

SOLUTIONS[("C++", "Smart Pointer Linked List")] = '''#include <iostream>
#include <memory>

template <typename T>
class List {
    struct Node {
        T value;
        std::unique_ptr<Node> next;
    };

    std::unique_ptr<Node> head_;

public:
    void push_front(T value) {
        head_ = std::make_unique<Node>(Node{std::move(value), std::move(head_)});
    }

    bool remove(const T &value) {
        for (auto cursor = &head_; *cursor; cursor = &(*cursor)->next) {
            if ((*cursor)->value == value) {
                *cursor = std::move((*cursor)->next);
                return true;
            }
        }
        return false;
    }

    bool contains(const T &value) const {
        for (Node *node = head_.get(); node; node = node->next.get())
            if (node->value == value) return true;
        return false;
    }
};

int main() {
    List<int> list;
    list.push_front(2);
    list.push_front(1);
    std::cout << list.contains(2) << ' ' << list.remove(1) << '\\n';
}'''

SOLUTIONS[("C++", "Event Scheduler")] = '''#include <chrono>
#include <iostream>
#include <queue>
#include <string>

using Clock = std::chrono::steady_clock;

struct Event {
    Clock::time_point when;
    std::string task;
    std::chrono::seconds repeat{0};

    bool operator<(const Event &other) const { return when > other.when; }
};

int main() {
    std::priority_queue<Event> queue;
    auto now = Clock::now();
    queue.push({now + std::chrono::seconds(1), "backup", std::chrono::seconds(60)});
    queue.push({now + std::chrono::seconds(3), "reminder", std::chrono::seconds(0)});

    while (!queue.empty()) {
        Event event = queue.top();
        queue.pop();
        std::cout << "run: " << event.task << "\\n";
        if (event.repeat.count() > 0)
            queue.push({event.when + event.repeat, event.task, event.repeat});
    }
}'''

SOLUTIONS[("C++", "Matrix Library")] = '''#include <stdexcept>
#include <vector>

template <typename T>
class Matrix {
    std::vector<std::vector<T>> data_;

public:
    Matrix(size_t rows, size_t cols, T fill = T{})
        : data_(rows, std::vector<T>(cols, fill)) {}

    size_t rows() const { return data_.size(); }
    size_t cols() const { return data_.empty() ? 0 : data_[0].size(); }

    Matrix operator+(const Matrix &other) const {
        if (rows() != other.rows() || cols() != other.cols())
            throw std::invalid_argument("size mismatch");
        Matrix result(rows(), cols());
        for (size_t r = 0; r < rows(); r++)
            for (size_t c = 0; c < cols(); c++)
                result.data_[r][c] = data_[r][c] + other.data_[r][c];
        return result;
    }

    Matrix operator*(const Matrix &other) const {
        if (cols() != other.rows()) throw std::invalid_argument("size mismatch");
        Matrix result(rows(), other.cols());
        for (size_t r = 0; r < rows(); r++)
            for (size_t c = 0; c < other.cols(); c++)
                for (size_t k = 0; k < cols(); k++)
                    result.data_[r][c] += data_[r][k] * other.data_[k][c];
        return result;
    }
};'''

SOLUTIONS[("Java", "Library Management System")] = '''import java.util.ArrayList;
import java.util.List;

class Book {
    String title;
    boolean onLoan;
}

class Member {
    String name;
}

class Loan {
    Book book;
    Member member;
    long dueDate;
    long returnDate;
    double finePerDay = 2.0;

    double fine() {
        long lateDays = Math.max(0, returnDate - dueDate);
        return lateDays * finePerDay;
    }
}

public class Library {
    List<Book> books = new ArrayList<>();
    List<Member> members = new ArrayList<>();

    void borrow(Book book, Member member, long dueDate) {
        if (book.onLoan) throw new IllegalStateException("book already on loan");
        book.onLoan = true;
    }
}'''

SOLUTIONS[("Java", "Multi-threaded Downloader")] = '''import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.util.List;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.TimeUnit;

public class Downloader {
    public static void main(String[] args) throws Exception {
        List<String> urls = List.of("https://example.com/a", "https://example.com/b");
        ExecutorService pool = Executors.newFixedThreadPool(4);
        HttpClient client = HttpClient.newHttpClient();

        for (String url : urls) {
            pool.submit(() -> {
                try {
                    HttpResponse<String> response = client.send(
                        HttpRequest.newBuilder(URI.create(url)).build(),
                        HttpResponse.BodyHandlers.ofString());
                    System.out.println(url + " -> " + response.statusCode());
                } catch (Exception error) {
                    System.out.println(url + " failed: " + error.getMessage());
                }
            });
        }

        pool.shutdown();
        pool.awaitTermination(1, TimeUnit.MINUTES);
    }
}'''

SOLUTIONS[("Java", "Chat Room Server")] = '''import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.ServerSocket;
import java.net.Socket;
import java.util.Set;
import java.util.concurrent.ConcurrentHashMap;

public class ChatServer {
    static Set<PrintWriter> clients = ConcurrentHashMap.newKeySet();

    public static void main(String[] args) throws IOException {
        ServerSocket server = new ServerSocket(5000);
        while (true) {
            Socket socket = server.accept();
            new Thread(() -> handle(socket)).start();
        }
    }

    static void handle(Socket socket) {
        try (BufferedReader in = new BufferedReader(
                 new InputStreamReader(socket.getInputStream()));
             PrintWriter out = new PrintWriter(socket.getOutputStream(), true)) {
            clients.add(out);
            String line;
            while ((line = in.readLine()) != null) {
                for (PrintWriter client : clients) client.println(line);
            }
        } catch (IOException ignored) {
        } finally {
            clients.removeIf(PrintWriter::checkError);
        }
    }
}'''

SOLUTIONS[("Java", "Expression Evaluator")] = '''import java.util.ArrayDeque;
import java.util.Deque;

public class Evaluator {
    static int precedence(char op) {
        return op == '+' || op == '-' ? 1 : op == '*' || op == '/' ? 2 : 0;
    }

    static double apply(char op, double right, double left) {
        switch (op) {
            case '+': return left + right;
            case '-': return left - right;
            case '*': return left * right;
            case '/': return left / right;
            default: throw new IllegalArgumentException("bad operator");
        }
    }

    public static double eval(String text) {
        Deque<Double> values = new ArrayDeque<>();
        Deque<Character> operators = new ArrayDeque<>();

        for (int i = 0; i < text.length(); i++) {
            char ch = text.charAt(i);
            if (Character.isDigit(ch)) {
                double number = 0;
                while (i < text.length() && Character.isDigit(text.charAt(i)))
                    number = number * 10 + (text.charAt(i++) - '0');
                values.push(number);
                i--;
            } else if (ch == '(') {
                operators.push(ch);
            } else if (ch == ')') {
                while (operators.peek() != '(')
                    values.push(apply(operators.pop(), values.pop(), values.pop()));
                operators.pop();
            } else if (ch == '+' || ch == '-' || ch == '*' || ch == '/') {
                while (!operators.isEmpty() && precedence(operators.peek()) >= precedence(ch))
                    values.push(apply(operators.pop(), values.pop(), values.pop()));
                operators.push(ch);
            }
        }

        while (!operators.isEmpty())
            values.push(apply(operators.pop(), values.pop(), values.pop()));
        return values.pop();
    }
}'''

SOLUTIONS[("C#", "Hotel Booking Console")] = '''using System;
using System.Collections.Generic;
using System.Linq;

record Booking(int Room, DateTime CheckIn, DateTime CheckOut);

class Hotel {
    private readonly List<Booking> bookings = new();

    public bool Book(int room, DateTime from, DateTime to) {
        bool overlap = bookings.Any(b =>
            b.Room == room && from < b.CheckOut && to > b.CheckIn);
        if (overlap) return false;
        bookings.Add(new Booking(room, from, to));
        return true;
    }

    public IEnumerable<Booking> ForRoom(int room) =>
        bookings.Where(b => b.Room == room).OrderBy(b => b.CheckIn);
}'''

SOLUTIONS[("C#", "Async Weather Fetcher")] = '''using System;
using System.Linq;
using System.Net.Http;
using System.Threading.Tasks;

class Weather {
    static readonly HttpClient http = new();

    static async Task Main() {
        string[] cities = { "London", "Paris", "Tokyo" };
        Task<string>[] tasks = cities.Select(Get).ToArray();
        string[] results = await Task.WhenAll(tasks);
        foreach (string result in results) Console.WriteLine(result);
    }

    static async Task<string> Get(string city) {
        try {
            string json = await http.GetStringAsync($"https://wttr.in/{city}?format=3");
            return json.Trim();
        } catch (Exception error) {
            return $"{city}: failed ({error.Message})";
        }
    }
}'''

SOLUTIONS[("C#", "Task Board")] = '''using System;
using System.Collections.Generic;

enum Column { ToDo, Doing, Done }

record TaskItem(string Title, Column Column);

class Board {
    private readonly List<TaskItem> items = new();

    public void Add(string title) => items.Add(new TaskItem(title, Column.ToDo));

    public void Move(string title, Column to) {
        int index = items.FindIndex(task => task.Title == title);
        if (index >= 0) items[index] = items[index] with { Column = to };
    }

    public void Print() {
        foreach (Column column in Enum.GetValues<Column>()) {
            Console.WriteLine($"--- {column} ---");
            foreach (TaskItem task in items.FindAll(task => task.Column == column))
                Console.WriteLine(task.Title);
        }
    }
}'''

SOLUTIONS[("C#", "Unit Converter Library")] = '''using System;

public static class Converter {
    public static double Length(double value, string from, string to) {
        double metres = from switch {
            "m" => value,
            "ft" => value * 0.3048,
            _ => throw new ArgumentException($"unknown unit {from}")
        };
        return to switch {
            "m" => metres,
            "ft" => metres / 0.3048,
            _ => throw new ArgumentException($"unknown unit {to}")
        };
    }

    public static double CelsiusToFahrenheit(double celsius) => celsius * 9 / 5 + 32;
}'''
