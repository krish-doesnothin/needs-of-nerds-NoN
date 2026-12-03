from courses.content import python_advanced, python_basics, python_intermediate
from courses.content.base import course

COURSE = course(
    "python",
    "Python",
    "core",
    "Beginner",
    "Py",
    "#3776AB",
    42,
    "The readable language behind automation, data and AI.",
    "Python is the friendliest place to start and still the language professionals reach for "
    "when they need results fast. This course takes you from your first print statement to "
    "decorators, databases, concurrency and tested project structure, with a quiz gate after "
    "every chapter and a practice bank on each topic.",
    python_basics.CHAPTERS + python_intermediate.CHAPTERS + python_advanced.CHAPTERS,
)
