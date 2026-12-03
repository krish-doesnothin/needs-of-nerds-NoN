from courses.content.base import chapter as C, course

COURSE = course(
    "r", "R", "data", "Intermediate", "R", "#276DC3", 16,
    "Statistical computing and data analysis.",
    "R was built by statisticians for statistics. Vectors and data frames make analysis compact, and "
    "the tidyverse and ggplot2 add modern tooling. This course covers vectors, data frames, "
    "summaries, visualisation and simple modelling.",
    [
        C(
            "Introduction to R", "b",
            "Assign values with <-; Create vectors; Use built-in functions",
            "R is an interpreted language for statistics and data analysis. Values are assigned with <- (or =) and the basic structure is a vector, which can hold numbers, strings or logicals. Built-in functions such as mean and length operate on whole vectors at once.",
            'name <- "Ada"\nxp <- c(750, 900, 300)\nmean_xp <- mean(xp)\n\nprint(name)\nprint(xp)\ncat("Average XP:", mean_xp, "\\n")',
            '[1] "Ada"\n[1] 750 900 300\nAverage XP: 650',
            syntax='x <- 10\nvalues <- c(1, 2, 3)\nmean(values)\nlength(values)\nprint(x)',
            real="A research team computes summary statistics on survey responses with a handful of R expressions.",
            mistakes="Using <- inside a function argument where = is required; Forgetting that vectors are indexed from 1",
            notes="RStudio is the common IDE; Rscript runs files from a terminal.",
            terms="Vector: an ordered collection of same-type values; Vectorisation: applying an operation to every element at once",
            tasks="""
basic|Assign and print|Assign 42 to x and print it.||42|assignment|Use <-.
basic|Create a vector|Create a numeric vector of three values and print it.||3 values|c()|Use c().
intermediate|Average|Compute the mean of a numeric vector.||650|mean|One call.
intermediate|Vector maths|Multiply every element of a vector by 2 and print it.||[1] 2 4 6|vectorisation|Use values * 2.
advanced|Sequence|Create a sequence from 1 to 10 and print its length.||10|seq, length|seq(1, 10).
""",
            quiz="""
Which operator assigns in R?|<-;==;:=;->> |0|<- is the idiomatic assignment.|Assignment
Where does R vector indexing start?|1;0;-1;Depends on the type|0|R indexes from one.|Vectors
""",
        ),
        C(
            "Data Frames", "b",
            "Build and inspect data frames; Select rows and columns; Read a CSV file",
            "A data frame is R's table: columns of equal length, each with its own type. str() and head() describe a data frame quickly, and read.csv loads real data. You select columns with $ or [[ ]] and rows with logical conditions.",
            'students <- data.frame(\n  name = c("Ada", "Grace", "Alan"),\n  xp = c(750, 900, 300),\n  stringsAsFactors = FALSE\n)\n\nstudents$xp\nstudents[students$xp > 500, ]\nhead(students, 2)',
            "The xp column, the rows with more than 500 XP, and the first two rows.",
            syntax='df <- data.frame(col = c(1, 2))\ndf$col\ndf[df$col > 1, ]\nstr(df)\nhead(df, 5)\nread.csv("data.csv")',
            real="A course report loads exported scores into a data frame and filters completed students.",
            mistakes="Forgetting the comma in df[condition, ] and selecting columns instead of rows; Treating strings as factors unintentionally",
            notes="Use na.rm = TRUE in summaries when data contains missing values.",
            terms="Data frame: a table of columns with types; Factor: R's categorical type",
            tasks="""
basic|Build a data frame|Create a data frame with name and xp columns.||3 rows|data.frame|Pass vectors.
basic|Inspect structure|Print str() and head() of a data frame.||structure shown|str, head|Two calls.
intermediate|Filter rows|Return rows where xp is above 500.||2 rows|subsetting|Keep the trailing comma.
intermediate|Select a column|Print the xp column with $ and with [[ ]].||same values|$, [[ ]]|Both should match.
advanced|Add a column|Add a level column using ifelse on xp and print the frame.||new column|ifelse|Assign with $.
""",
            quiz="""
What is a data frame?|A table of typed columns;A vector;A function;A list of files|0|Columns share a length.|Data frames
Which function shows the first rows?|head;str;tail;print|0|head shows the top rows.|Inspection
""",
        ),
        C(
            "Summaries and Grouping", "i",
            "Summarise columns with mean and table; Group with aggregate or tapply; Handle missing values",
            "Summaries answer most analysis questions. table() counts categories, tapply() applies a function per group and aggregate() groups a data frame. Missing values require na.rm = TRUE or explicit handling, because any NA can poison a mean.",
            'scores <- data.frame(\n  section = c("beginner", "beginner", "advanced", "advanced"),\n  percent = c(80, 90, 70, NA)\n)\n\nmean(scores$percent, na.rm = TRUE)\ntable(scores$section)\naggregate(percent ~ section, data = scores, FUN = mean, na.rm = TRUE)',
            "The overall mean ignoring NA, counts per section, and mean percent per section.",
            syntax='mean(x, na.rm = TRUE)\ntable(df$category)\ntapply(df$value, df$group, mean)\naggregate(value ~ group, data = df, FUN = mean)',
            real="An instructor groups quiz attempts by chapter to see which topics need more explanation.",
            mistakes="Forgetting na.rm and getting NA for every mean; Using table() on a numeric column when cut() is needed",
            notes="complete.cases(df) returns a logical vector of rows with no missing values.",
            terms="Aggregation: computing a summary per group; NA: R's missing value marker",
            tasks="""
basic|Mean with NA|Compute the mean of a vector containing NA.||value|na.rm|Pass na.rm = TRUE.
basic|Count categories|Count values per category with table.||counts|table|One call.
intermediate|Group mean|Compute mean percent per section with aggregate.||rows|aggregate|Formula syntax.
intermediate|Apply per group|Use tapply to sum xp per level.||sums|tapply|Group vector second.
advanced|Drop missing rows|Remove rows with any NA and print the row count.||2|complete.cases|Subset the frame.
""",
            quiz="""
What does na.rm = TRUE do?|Ignores missing values;Removes columns;Fills NA with zero;Errors|0|It excludes NA from the calculation.|Missing data
Which function applies a function per group?|tapply;apply;lapply;mapply|0|tapply takes a group vector.|Grouping
""",
        ),
        C(
            "Visualisation", "i",
            "Plot with base graphics; Build a ggplot2 chart; Choose the right chart type",
            "Plots reveal patterns that summaries hide. Base graphics provide quick plot(), hist() and boxplot() calls, while ggplot2 builds charts by adding layers: data, aesthetic mapping and geometry. Bar charts compare categories, histograms show distributions and scatter plots show relationships.",
            'library(ggplot2)\n\nscores <- data.frame(\n  chapter = c("Loops", "Strings", "Functions"),\n  percent = c(85, 72, 91)\n)\n\nplot(scores$percent, type = "b")\n\nggplot(scores, aes(x = chapter, y = percent, fill = chapter)) +\n  geom_col() +\n  labs(title = "Average quiz score", y = "Percent") +\n  theme_minimal()',
            "A base line plot and a bar chart of average scores per chapter.",
            syntax='plot(x, y)\nhist(values)\nboxplot(value ~ group, data = df)\n\nggplot(df, aes(x = a, y = b)) + geom_col() + theme_minimal()',
            real="A dashboard chart of completions per week makes a drop in engagement obvious immediately.",
            mistakes="Using a pie chart for many categories; Forgetting to map a variable with aes() inside ggplot",
            notes="Add geom_point for scatter, geom_line for trends and geom_col for comparisons.",
            terms="Aesthetic: a mapping from data to a visual property; Geometry: the layer that draws the data",
            tasks="""
basic|Histogram|Plot a histogram of 20 numbers.||chart|hist|One call.
basic|Bar chart|Create a bar chart of three category values with geom_col.||chart|ggplot, geom_col|Map x and y in aes.
intermediate|Scatter plot|Plot two numeric columns against each other.||chart|geom_point|Add labels with labs.
intermediate|Boxplot by group|Draw a boxplot of percent by section.||chart|boxplot|Formula syntax.
advanced|Labelled chart|Build a ggplot bar chart with a title, axis label and minimal theme.||chart|ggplot, labs, theme_minimal|Three additions.
""",
            quiz="""
Which geometry draws bars from values?|geom_col;geom_bar only;geom_point;geom_line|0|geom_col uses the y value directly.|ggplot2
What does aes() define?|Data-to-visual mappings;A theme;A file path;A colour constant|0|Aesthetics map variables.|Aesthetics
""",
        ),
        C(
            "Functions and Linear Models", "a",
            "Write your own functions; Fit and interpret a linear model; Apply functions across lists",
            "Functions in R are values created with function(). A linear model is fitted with lm(y ~ x, data = df) and inspected with summary(), which reports coefficients, standard errors and R-squared. The apply family maps functions over lists or margins of a data frame.",
            'students <- data.frame(xp = c(300, 600, 900, 1200), projects = c(1, 2, 3, 5))\n\nlevel <- function(xp) {\n  if (xp >= 900) "Advanced" else if (xp >= 400) "Coder" else "Beginner"\n}\n\nstudents$level <- sapply(students$xp, level)\nmodel <- lm(projects ~ xp, data = students)\nprint(students)\nprint(summary(model)$r.squared)',
            "The frame with a level column, and the model's R-squared value.",
            syntax='f <- function(x) { x * 2 }\nsapply(values, f)\nlapply(list, f)\nmodel <- lm(y ~ x, data = df)\nsummary(model)',
            real="A product team fits a simple model to see whether practice time predicts project completion.",
            mistakes="Assuming correlation from a model proves causation; Forgetting that lm needs a data frame for formula terms",
            notes="Use predict(model, newdata) to score new observations.",
            terms="Coefficient: the estimated effect of a predictor; R-squared: the share of variance explained by the model",
            tasks="""
basic|Write a function|Create a function that doubles a number and call it.||20|function()|Assign it to a name.
basic|Sapply|Apply a function to each element of a numeric vector with sapply.||results|sapply|Pass the vector and function.
intermediate|Conditional function|Write level(xp) returning Beginner, Coder or Advanced.||Advanced|if/else|Order the thresholds.
intermediate|Fit a model|Fit lm(projects ~ xp, data = students) and print the coefficients.||coefficients|lm|Use summary or coef.
advanced|Model quality|Print the R-squared of a fitted model rounded to two decimals.||0.98|summary|Extract $r.squared.
""",
            quiz="""
Which function fits a linear model?|lm;glm only;fit;model|0|lm fits linear models.|Modelling
What does R-squared measure?|Variance explained by the model;The number of rows;The model's runtime;The intercept only|0|It ranges from 0 to 1.|Statistics
""",
        ),
    ],
    comment="# ",
)
