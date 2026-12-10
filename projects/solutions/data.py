"""Source-code solutions for SQL, R, Bash and data-structure projects."""

SOLUTIONS = {}

SOLUTIONS[("SQL", "Library Database Design")] = '''CREATE TABLE books (
  id INTEGER PRIMARY KEY,
  title TEXT NOT NULL,
  author TEXT NOT NULL
);

CREATE TABLE members (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL
);

CREATE TABLE loans (
  id INTEGER PRIMARY KEY,
  book_id INTEGER NOT NULL REFERENCES books(id),
  member_id INTEGER NOT NULL REFERENCES members(id),
  loan_date DATE NOT NULL CHECK (loan_date <= CURRENT_DATE),
  return_date DATE
);'''

SOLUTIONS[("SQL", "Sales Reporting Queries")] = '''SELECT
  strftime('%Y-%m', o.created_at) AS month,
  p.name,
  SUM(oi.quantity * oi.price) AS revenue,
  RANK() OVER (
    PARTITION BY strftime('%Y-%m', o.created_at)
    ORDER BY SUM(oi.quantity * oi.price) DESC
  ) AS rank
FROM orders o
JOIN order_items oi ON oi.order_id = o.id
JOIN products p ON p.id = oi.product_id
GROUP BY month, p.name;'''

SOLUTIONS[("SQL", "Employee Hierarchy")] = '''WITH RECURSIVE team AS (
  SELECT id, name, manager_id, 0 AS depth
  FROM employees
  WHERE id = 1

  UNION ALL

  SELECT e.id, e.name, e.manager_id, t.depth + 1
  FROM employees e
  JOIN team t ON e.manager_id = t.id
)
SELECT id, name, depth
FROM team
ORDER BY depth, name;'''

SOLUTIONS[("SQL", "Customer Churn Detection")] = '''SELECT c.*
FROM customers c
WHERE NOT EXISTS (
  SELECT 1
  FROM orders o
  WHERE o.customer_id = c.id
    AND o.created_at >= CURRENT_DATE - INTERVAL '90 days'
);

CREATE INDEX idx_orders_created_at ON orders (created_at);'''

SOLUTIONS[("R", "Sales Data Cleaner")] = '''library(dplyr)

sales <- read.csv("sales.csv")

clean <- sales %>%
  filter(!is.na(store), !is.na(amount)) %>%
  distinct() %>%
  group_by(store) %>%
  summarise(total = sum(amount, na.rm = TRUE))

write.csv(clean, "sales_clean.csv", row.names = FALSE)'''

SOLUTIONS[("R", "Student Grade Visualizer")] = '''library(ggplot2)

grades <- read.csv("grades.csv")

ggplot(grades, aes(x = score)) +
  geom_histogram(bins = 10, fill = "#762EFF", color = "white") +
  facet_wrap(~ subject) +
  theme_minimal()

ggplot(grades, aes(x = subject, y = score)) +
  geom_boxplot() +
  theme_minimal()'''

SOLUTIONS[("R", "Linear Regression Analysis")] = '''data <- read.csv("houses.csv")
model <- lm(price ~ size + bedrooms + distance, data = data)

summary(model)
plot(model)

# Each coefficient is the price change for one extra unit of that feature.
# R-squared shows how much of the price difference the model explains.'''

SOLUTIONS[("R", "Monte Carlo Simulation")] = '''set.seed(42)
trials <- 10000

wins <- replicate(trials, sum(sample(1:6, 2, replace = TRUE)) == 7)
probability <- mean(wins)
error <- sqrt(probability * (1 - probability) / trials)

cat("Probability:", probability,
    "95% CI:", probability - 1.96 * error, "to", probability + 1.96 * error, "\\n")'''

SOLUTIONS[("Bash", "Automated Backup Script")] = '''#!/usr/bin/env bash
set -euo pipefail

source_dir="${1:?usage: backup.sh DIR}"
destination="${2:-./backups}"
mkdir -p "$destination"

stamp=$(date +%Y-%m-%d)
tar -czf "$destination/backup-$stamp.tar.gz" "$source_dir"
find "$destination" -name 'backup-*.tar.gz' -mtime +7 -delete'''

SOLUTIONS[("Bash", "Disk Usage Reporter")] = '''#!/usr/bin/env bash
set -euo pipefail

dir="${1:?usage: usage.sh DIR [LIMIT_MB]}"
limit="${2:-1000}"

du -sm "$dir"/* 2>/dev/null | sort -rn | head -10

total=$(du -sm "$dir" | cut -f1)
if (( total > limit )); then
  echo "Warning: $dir uses ${total} MB (limit ${limit} MB)" >&2
  exit 2
fi'''

SOLUTIONS[("Bash", "Log Rotation Script")] = '''#!/usr/bin/env bash
set -euo pipefail

dir="${1:?usage: rotate.sh DIR [KEEP]}"
keep="${2:-5}"
[[ -d "$dir" ]] || { echo "no such folder: $dir" >&2; exit 1; }

stamp=$(date +%Y%m%d)
for log in "$dir"/*.log; do
  [[ -f "$log" ]] || continue
  mv "$log" "$log.$stamp"
  gzip "$log.$stamp"
done

ls -1t "$dir"/*.gz 2>/dev/null | tail -n +"$((keep + 1))" | xargs -r rm --'''

SOLUTIONS[("Bash", "Website Health Checker")] = '''#!/usr/bin/env bash
set -euo pipefail

file="${1:?usage: check.sh FILE}"
while IFS= read -r url; do
  code=$(curl -s -o /dev/null -w '%{http_code}' "$url")
  if [[ "$code" == 2* ]]; then
    printf '\\033[32m%s %s\\033[0m\\n' "$code" "$url"
  else
    printf '\\033[31m%s %s\\033[0m\\n' "$code" "$url"
  fi
done < "$file"'''

SOLUTIONS[("Data Structures & Algorithms", "Autocomplete Trie")] = '''class TrieNode:
    def __init__(self):
        self.children = {}
        self.count = 0


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for char in word:
            node = node.children.setdefault(char, TrieNode())
        node.count += 1

    def suggestions(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return []
            node = node.children[char]
        return sorted(self._collect(node, prefix), key=lambda item: -item[1])

    def _collect(self, node, prefix):
        found = [(prefix, node.count)] if node.count else []
        for char, child in node.children.items():
            found += self._collect(child, prefix + char)
        return found'''

SOLUTIONS[("Data Structures & Algorithms", "Graph Route Planner")] = '''import heapq


def dijkstra(graph, start, end):
    distances = {node: float("inf") for node in graph}
    previous = {}
    distances[start] = 0
    queue = [(0, start)]

    while queue:
        cost, node = heapq.heappop(queue)
        if node == end:
            break
        if cost > distances[node]:
            continue
        for neighbour, weight in graph[node]:
            new_cost = cost + weight
            if new_cost < distances[neighbour]:
                distances[neighbour] = new_cost
                previous[neighbour] = node
                heapq.heappush(queue, (new_cost, neighbour))

    path = [end]
    while path[-1] != start:
        path.append(previous[path[-1]])
    return distances[end], path[::-1]'''

SOLUTIONS[("Data Structures & Algorithms", "LRU Cache")] = '''class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.items = {}
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add(self, node):
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node

    def get(self, key):
        if key not in self.items:
            return None
        node = self.items[key]
        self._remove(node)
        self._add(node)
        return node.value

    def put(self, key, value):
        if key in self.items:
            self._remove(self.items[key])
        node = Node(key, value)
        self.items[key] = node
        self._add(node)
        if len(self.items) > self.capacity:
            oldest = self.tail.prev
            self._remove(oldest)
            del self.items[oldest.key]'''

SOLUTIONS[("Data Structures & Algorithms", "Task Scheduler with Topological Sort")] = '''from collections import defaultdict, deque


def order(tasks, dependencies):
    graph = defaultdict(list)
    indegree = {task: 0 for task in tasks}

    for before, after in dependencies:
        graph[before].append(after)
        indegree[after] += 1

    queue = deque([task for task in tasks if indegree[task] == 0])
    result = []

    while queue:
        task = queue.popleft()
        result.append(task)
        for following in graph[task]:
            indegree[following] -= 1
            if indegree[following] == 0:
                queue.append(following)

    if len(result) != len(tasks):
        raise ValueError("circular dependency")
    return result'''
