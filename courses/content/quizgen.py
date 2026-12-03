"""Build extra quiz items from authored chapter code, output and definitions.

Nothing is invented: output questions reuse the authored expected output and
definition questions reuse the authored glossary of the same course.
"""

DISTRACTORS = [
    "The program prints nothing at all.",
    "A syntax error stops the program before it runs.",
    "A runtime error appears on the first line.",
    "The program asks for input and waits forever.",
]


def output_question(chapter, index):
    correct = (chapter.get("example_output") or "").strip()
    if not correct or len(correct) > 120:
        return None
    choices = DISTRACTORS[:3]
    position = index % 4
    choices.insert(position, correct)
    return {
        "prompt": "What is printed by this program?",
        "code": chapter.get("example_code", ""),
        "choices": choices,
        "correct_index": position,
        "explanation": f"The program produces exactly: {correct}",
        "concept": "Reading program output",
        "kind": "output",
    }


def definition_question(chapter, all_terms, index):
    terms = chapter.get("terms") or []
    if not terms:
        return None
    target = terms[0]
    others = []
    for term in all_terms:
        if term["meaning"] != target["meaning"] and term["meaning"] not in others:
            others.append(term["meaning"])
        if len(others) == 3:
            break
    if len(others) < 3:
        return None
    position = (index + 1) % 4
    choices = others[:3]
    choices.insert(position, target["meaning"])
    return {
        "prompt": f"What does “{target['term']}” mean in this course?",
        "code": "",
        "choices": choices,
        "correct_index": position,
        "explanation": f"{target['term']}: {target['meaning']}",
        "concept": target["term"],
        "kind": "concept",
    }


def build_questions(chapter, all_terms, index=0):
    questions = list(chapter.get("quiz", []))
    extra_output = output_question(chapter, index)
    if extra_output:
        questions.append(extra_output)
    extra_definition = definition_question(chapter, all_terms, index)
    if extra_definition:
        questions.append(extra_definition)
    for order, question in enumerate(questions, start=1):
        question["order"] = order
    return questions
