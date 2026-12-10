"""Source-code solutions for Go, Rust, Kotlin, Swift, Ruby and Dart projects."""

SOLUTIONS = {}

SOLUTIONS[("Go", "URL Shortener")] = '''package main

import (
	"fmt"
	"math/rand"
	"net/http"
	"sync"
)

var (
	mu    sync.Mutex
	links = map[string]string{}
)

func main() {
	http.HandleFunc("/shorten", func(w http.ResponseWriter, r *http.Request) {
		long := r.URL.Query().Get("url")
		code := fmt.Sprintf("%06d", rand.Intn(1000000))
		mu.Lock()
		links[code] = long
		mu.Unlock()
		fmt.Fprintf(w, "/%s", code)
	})

	http.HandleFunc("/", func(w http.ResponseWriter, r *http.Request) {
		mu.Lock()
		long := links[r.URL.Path[1:]]
		mu.Unlock()
		if long == "" {
			http.NotFound(w, r)
			return
		}
		http.Redirect(w, r, long, http.StatusFound)
	})

	http.ListenAndServe(":8080", nil)
}'''

SOLUTIONS[("Go", "Concurrent Web Crawler")] = '''package main

import (
	"fmt"
	"net/http"
	"sync"
)

func main() {
	start := "https://example.com"
	seen := map[string]bool{start: true}
	var mu sync.Mutex
	var wg sync.WaitGroup
	queue := make(chan string, 100)
	queue <- start

	for i := 0; i < 5; i++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			for url := range queue {
				response, err := http.Get(url)
				if err != nil {
					continue
				}
				mu.Lock()
				fmt.Println(url, response.StatusCode)
				mu.Unlock()
				response.Body.Close()
			}
		}()
	}

	wg.Wait()
}'''

SOLUTIONS[("Go", "Key-Value Store with TTL")] = '''package main

import (
	"sync"
	"time"
)

type item struct {
	value  string
	expiry time.Time
}

type Store struct {
	mu   sync.Mutex
	data map[string]item
}

func NewStore() *Store {
	store := &Store{data: map[string]item{}}
	go func() {
		for range time.Tick(time.Second) {
			store.mu.Lock()
			for key, entry := range store.data {
				if time.Now().After(entry.expiry) {
					delete(store.data, key)
				}
			}
			store.mu.Unlock()
		}
	}()
	return store
}

func (store *Store) Set(key, value string, ttl time.Duration) {
	store.mu.Lock()
	store.data[key] = item{value, time.Now().Add(ttl)}
	store.mu.Unlock()
}

func (store *Store) Get(key string) (string, bool) {
	store.mu.Lock()
	defer store.mu.Unlock()
	entry, ok := store.data[key]
	return entry.value, ok
}'''

SOLUTIONS[("Go", "CLI Todo with Cobra")] = '''package main

import (
	"encoding/json"
	"os"

	"github.com/spf13/cobra"
)

type Task struct {
	Title string `json:"title"`
	Done  bool   `json:"done"`
}

var file = "tasks.json"

func load() []Task {
	data, _ := os.ReadFile(file)
	var tasks []Task
	json.Unmarshal(data, &tasks)
	return tasks
}

func save(tasks []Task) {
	data, _ := json.MarshalIndent(tasks, "", "  ")
	os.WriteFile(file, data, 0644)
}

func main() {
	root := &cobra.Command{Use: "todo"}

	root.AddCommand(&cobra.Command{
		Use: "add [title]",
		Run: func(cmd *cobra.Command, args []string) {
			tasks := append(load(), Task{Title: args[0]})
			save(tasks)
		},
	})

	root.AddCommand(&cobra.Command{
		Use: "list",
		Run: func(cmd *cobra.Command, args []string) {
			for index, task := range load() {
				println(index+1, task.Title)
			}
		},
	})

	root.Execute()
}'''

SOLUTIONS[("Rust", "Word Frequency Counter")] = '''use std::collections::HashMap;
use std::fs::File;
use std::io::{BufRead, BufReader};

fn main() -> std::io::Result<()> {
    let file = File::open("text.txt")?;
    let mut counts: HashMap<String, usize> = HashMap::new();

    for line in BufReader::new(file).lines() {
        for word in line?.split_whitespace() {
            *counts.entry(word.to_lowercase()).or_insert(0) += 1;
        }
    }

    let mut pairs: Vec<_> = counts.into_iter().collect();
    pairs.sort_by(|a, b| b.1.cmp(&a.1));
    for (word, count) in pairs.iter().take(10) {
        println!("{word}: {count}");
    }
    Ok(())
}'''

SOLUTIONS[("Rust", "Ownership-Safe Stack")] = '''#[derive(Default)]
struct Stack<T> {
    items: Vec<T>,
}

impl<T> Stack<T> {
    fn new() -> Self {
        Self { items: Vec::new() }
    }

    fn push(&mut self, value: T) {
        self.items.push(value);
    }

    fn pop(&mut self) -> Option<T> {
        self.items.pop()
    }

    fn peek(&self) -> Option<&T> {
        self.items.last()
    }
}

fn main() {
    let mut stack = Stack::new();
    stack.push(1);
    stack.push(2);
    println!("{:?}", stack.pop());
    println!("{:?}", stack.peek());
}'''

SOLUTIONS[("Rust", "Simple Bank with Traits")] = '''trait Account {
    fn deposit(&mut self, amount: f64);
    fn withdraw(&mut self, amount: f64) -> Result<(), String>;
    fn balance(&self) -> f64;
}

struct Savings {
    balance: f64,
}

impl Account for Savings {
    fn deposit(&mut self, amount: f64) {
        self.balance += amount;
    }

    fn withdraw(&mut self, amount: f64) -> Result<(), String> {
        if amount > self.balance {
            return Err("insufficient funds".into());
        }
        self.balance -= amount;
        Ok(())
    }

    fn balance(&self) -> f64 {
        self.balance
    }
}

fn main() {
    let mut accounts: Vec<Box<dyn Account>> = vec![Box::new(Savings { balance: 100.0 })];
    accounts[0].deposit(50.0);
    println!("{}", accounts[0].balance());
}'''

SOLUTIONS[("Rust", "Multi-threaded Prime Sieve")] = '''use std::sync::mpsc;
use std::thread;

fn main() {
    let limit = 100_000u64;
    let threads = 4;
    let (sender, receiver) = mpsc::channel();

    for thread_id in 0..threads {
        let sender = sender.clone();
        thread::spawn(move || {
            let mut count = 0u64;
            for number in (thread_id..limit).step_by(threads as usize) {
                if number > 2 && (2..=(number as f64).sqrt() as u64).all(|d| number % d != 0) {
                    count += 1;
                }
            }
            sender.send(count).unwrap();
        });
    }

    drop(sender);
    let total: u64 = receiver.iter().sum();
    println!("primes below {limit}: {total}");
}'''

SOLUTIONS[("Kotlin", "Notes App Data Layer")] = '''data class Note(val id: Int, val text: String, val tags: Set<String>)

sealed class Result<out T> {
    data class Success<T>(val value: T) : Result<T>()
    data class Failure(val message: String) : Result<Nothing>()
}

class NoteRepository(private val notes: List<Note>) {
    fun byTag(tag: String): Result<List<Note>> =
        Result.Success(notes.filter { tag in it.tags })

    fun all(): Result<List<Note>> = Result.Success(notes)
}'''

SOLUTIONS[("Kotlin", "Coroutine Weather Fetcher")] = '''import kotlinx.coroutines.delay
import kotlinx.coroutines.runBlocking
import kotlinx.coroutines.async
import kotlinx.coroutines.awaitAll

suspend fun fetch(source: String): String {
    delay(500)
    return "$source: 21C"
}

fun main() = runBlocking {
    val sources = listOf("alpha", "beta", "gamma")
    val results = sources.map { source ->
        async { fetch(source) }
    }.awaitAll()
    println(results.joinToString())
}'''

SOLUTIONS[("Kotlin", "Expense Tracker with Collections")] = '''data class Expense(val amount: Double, val category: String, val date: String)

fun main() {
    val expenses = listOf(
        Expense(12.5, "food", "2024-01-01"),
        Expense(30.0, "travel", "2024-01-02"),
        Expense(7.5, "food", "2024-01-03")
    )

    val totals = expenses.groupBy { it.category }
        .mapValues { (_, items) -> items.sumOf { it.amount } }

    totals.forEach { (category, total) ->
        println("%-10s %8.2f".format(category, total))
    }
}'''

SOLUTIONS[("Kotlin", "Type-Safe DSL for HTML")] = '''fun html(block: Tag.() -> Unit): String = Tag("html").apply(block).render()

class Tag(private val name: String) {
    private val children = mutableListOf<String>()

    fun text(value: String) {
        children += value
    }

    fun div(block: Tag.() -> Unit) {
        children += Tag("div").apply(block).render()
    }

    fun p(block: Tag.() -> Unit) {
        children += Tag("p").apply(block).render()
    }

    fun render(): String = "<$name>${children.joinToString("")}</$name>"
}

fun main() {
    println(html {
        div {
            p { text("Hello, world") }
        }
    })
}'''

SOLUTIONS[("Swift", "Habit Tracker iOS Model")] = '''import Foundation

struct Habit: Identifiable {
    let id = UUID()
    var name: String
    var completedDates: Set<Date> = []
}

func currentStreak(_ habit: Habit, calendar: Calendar = .current) -> Int {
    var streak = 0
    var day = calendar.startOfDay(for: Date())

    while habit.completedDates.contains(day) {
        streak += 1
        day = calendar.date(byAdding: .day, value: -1, to: day)!
    }
    return streak
}'''

SOLUTIONS[("Swift", "Async Image Loader")] = '''import UIKit

actor ImageCache {
    private var images: [URL: UIImage] = [:]

    func image(for url: URL) -> UIImage? {
        images[url]
    }

    func store(_ image: UIImage, for url: URL) {
        images[url] = image
    }
}

func loadImage(from url: URL, cache: ImageCache) async throws -> UIImage {
    if let cached = await cache.image(for: url) {
        return cached
    }
    let (data, _) = try await URLSession.shared.data(from: url)
    guard let image = UIImage(data: data) else {
        throw URLError(.badServerResponse)
    }
    await cache.store(image, for: url)
    return image
}'''

SOLUTIONS[("Swift", "Shape Drawing Library")] = '''protocol Shape {
    var area: Double { get }
    var perimeter: Double { get }
}

struct Circle: Shape {
    let radius: Double
    var area: Double { .pi * radius * radius }
    var perimeter: Double { 2 * .pi * radius }
}

struct Rectangle: Shape {
    let width: Double
    let height: Double
    var area: Double { width * height }
    var perimeter: Double { 2 * (width + height) }
}

func describe<T: Shape>(_ shape: T) {
    print("Area: \\(shape.area), Perimeter: \\(shape.perimeter)")
}'''

SOLUTIONS[("Swift", "Recipe Scaler")] = '''import Foundation

enum Unit: String {
    case g, kg, ml, l
}

struct Ingredient {
    var name: String
    var amount: Double
    var unit: Unit
}

func scale(_ ingredients: [Ingredient], from: Int, to: Int) throws -> [Ingredient] {
    guard from > 0, to > 0 else {
        throw NSError(domain: "Recipe", code: 1)
    }
    let factor = Double(to) / Double(from)
    return ingredients.map {
        Ingredient(name: $0.name, amount: $0.amount * factor, unit: $0.unit)
    }
}'''

SOLUTIONS[("Ruby", "Book Catalog CLI")] = '''require "yaml"

class Book
  attr_accessor :title, :author, :year

  def initialize(title, author, year)
    @title = title
    @author = author
    @year = year
  end

  def to_h
    { "title" => title, "author" => author, "year" => year }
  end
end

books = begin
  YAML.load_file("books.yml").map { |h| Book.new(h["title"], h["author"], h["year"]) }
rescue StandardError
  []
end

books << Book.new("Ruby Basics", "Jane Doe", 2024)
File.write("books.yml", books.map(&:to_h).to_yaml)

puts books.select { |book| book.title.downcase.include?("ruby") }.map(&:title)'''

SOLUTIONS[("Ruby", "Simple Rails-style Router")] = '''class Router
  def initialize
    @routes = {}
  end

  def get(path, &block)
    @routes[[:get, path]] = block
  end

  def call(env)
    method = env["REQUEST_METHOD"].downcase.to_sym
    path = env["PATH_INFO"]
    route = @routes.find { |(verb, pattern), _| verb == method && pattern == path }

    if route
      body = route.last.call
      [200, { "content-type" => "text/html" }, [body.to_s]]
    else
      [404, { "content-type" => "text/html" }, ["Not Found"]]
    end
  end
end'''

SOLUTIONS[("Ruby", "Markdown to HTML Converter")] = '''def to_html(markdown)
  html = markdown.lines.map do |line|
    if line.start_with?("### ")
      "<h3>#{line.sub("### ", "").strip}</h3>"
    elsif line.start_with?("## ")
      "<h2>#{line.sub("## ", "").strip}</h2>"
    elsif line.start_with?("# ")
      "<h1>#{line.sub("# ", "").strip}</h1>"
    elsif line.start_with?("- ")
      "<li>#{line.sub("- ", "").strip}</li>"
    else
      "<p>#{line.strip}</p>"
    end
  end
  html.join("\\n").gsub(/\\*\\*(.+?)\\*\\*/, "<strong>\\\\1</strong>")
end

puts to_html("# Title\\n**bold** text\\n- one\\n- two")'''

SOLUTIONS[("Ruby", "Parking Lot Simulator")] = '''class GarageFullError < StandardError; end

class Garage
  def initialize(spaces)
    @free = spaces
  end

  def park
    raise GarageFullError, "garage is full" if @free.zero?

    @free -= 1
  end

  def leave
    @free += 1
  end
end

garage = Garage.new(2)
10.times do
  begin
    garage.park
    puts "car parked"
  rescue GarageFullError => error
    puts error.message
  end
end'''

SOLUTIONS[("Dart", "Flutter Counter with Provider")] = '''import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

class Counter extends ChangeNotifier {
  int value = 0;

  void increment() {
    value++;
    notifyListeners();
  }
}

void main() => runApp(
      ChangeNotifierProvider(
        create: (_) => Counter(),
        child: MaterialApp(
          home: Consumer<Counter>(
            builder: (context, counter, _) => Scaffold(
              body: Center(child: Text('${counter.value}')),
              floatingActionButton: FloatingActionButton(
                onPressed: counter.increment,
                child: const Icon(Icons.add),
              ),
            ),
          ),
        ),
      ),
    );'''

SOLUTIONS[("Dart", "Async Quote Fetcher")] = '''Future<String> fetchQuote(String source) async {
  await Future.delayed(const Duration(milliseconds: 300));
  return 'Quote from $source';
}

Future<void> main() async {
  final sources = ['alpha', 'beta', 'gamma'];
  final results = await Future.wait(
    sources.map(fetchQuote).map((future) => future.catchError((_) => 'failed')),
  );
  results.forEach(print);
}'''

SOLUTIONS[("Dart", "Null-Safe Inventory")] = '''class Product {
  final String name;
  final double price;
  final double? discount;

  Product(this.name, this.price, [this.discount]);

  double get finalPrice => price - (discount ?? 0);
}

void main() {
  final items = [Product('Pen', 10, 2), Product('Book', 40)];
  for (final item in items) {
    print('${item.name}: ${item.finalPrice}');
  }
}'''

SOLUTIONS[("Dart", "Stream-based Sensor Simulator")] = '''import 'dart:async';

Stream<double> readings() {
  final controller = StreamController<double>();
  var value = 20.0;

  Timer.periodic(const Duration(milliseconds: 100), (timer) {
    value += 0.5;
    controller.add(value);
    if (value > 30) timer.cancel();
  });

  return controller.stream;
}

Future<void> main() async {
  await for (final reading in readings().where((value) => value < 28)) {
    print('reading: $reading');
  }
}'''
