"""Helpers that turn compact authored course data into chapter dictionaries."""
from django.utils.text import slugify

SECTIONS = {"b": "beginner", "i": "intermediate", "a": "advanced"}


def split_semicolons(text):
    return [part.strip() for part in (text or "").split(";") if part.strip()]


def parse_terms(raw):
    terms = []
    for item in split_semicolons(raw):
        if ":" in item:
            term, meaning = item.split(":", 1)
            terms.append({"term": term.strip(), "meaning": meaning.strip()})
    return terms


def parse_quiz(raw):
    questions = []
    for index, line in enumerate(
        [line for line in (raw or "").strip().splitlines() if line.strip()], start=1
    ):
        parts = [part.strip() for part in line.split("|")]
        parts += [""] * (5 - len(parts))
        prompt, choices, correct, explanation, concept = parts[:5]
        options = split_semicolons(choices)
        try:
            correct_index = int(correct)
        except ValueError:
            correct_index = 0
        if not options:
            continue
        questions.append(
            {
                "prompt": prompt,
                "choices": options,
                "correct_index": min(max(correct_index, 0), len(options) - 1),
                "explanation": explanation,
                "concept": concept or options[correct_index],
                "kind": "concept" if concept else "mcq",
                "order": index,
            }
        )
    return questions


def chapter(
    title,
    section,
    objectives,
    explanation,
    code,
    output,
    *,
    syntax="",
    real="",
    mistakes="",
    notes="",
    terms="",
    quiz="",
    summary="",
    kind="code",
):
    objectives_list = split_semicolons(objectives)
    if not summary:
        joined = "; ".join(objectives_list)
        summary = (
            f"You practised how to {joined}." if joined else "You completed this chapter."
        )
    return {
        "title": title,
        "slug": slugify(title),
        "section": SECTIONS.get(section, "beginner"),
        "objectives": objectives_list,
        "explanation": explanation.strip(),
        "syntax": syntax.strip() or "\n".join(code.strip().splitlines()[:2]),
        "example_code": code.strip(),
        "example_output": output.strip(),
        "real_world": real.strip(),
        "mistakes": split_semicolons(mistakes)
        or ["Copying code without typing it yourself, so the syntax never sticks."],
        "notes": split_semicolons(notes)
        or ["Type every example yourself and change one thing to see what happens."],
        "summary": summary.strip(),
        "terms": parse_terms(terms),
        "quiz": parse_quiz(quiz),
        "kind": kind,
    }


def course(slug, name, category, difficulty, icon, accent, hours, tagline, description, chapters, comment="#"):
    return {
        "slug": slug,
        "name": name,
        "category": category,
        "difficulty": difficulty,
        "icon": icon,
        "accent": accent,
        "hours": hours,
        "tagline": tagline,
        "description": description,
        "chapters": chapters,
        "comment": comment,
    }
