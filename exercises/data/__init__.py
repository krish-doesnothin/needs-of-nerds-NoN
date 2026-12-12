"""Question bank data. Each language module exports one LANG dict."""


def q(kind, difficulty, text, answer, why, options=None, code="", solution="", expected=""):
    """Build one question record for the seeder."""
    return {
        "kind": kind,
        "difficulty": difficulty,
        "text": text,
        "answer": answer,
        "why": why,
        "options": options or [],
        "code": code,
        "solution": solution,
        "expected": expected,
    }


from exercises.data import c, cpp, css, html, java, javascript, python, sql  # noqa: E402

LANGUAGES = [
    html.LANG,
    css.LANG,
    python.LANG,
    javascript.LANG,
    sql.LANG,
    java.LANG,
    c.LANG,
    cpp.LANG,
]
