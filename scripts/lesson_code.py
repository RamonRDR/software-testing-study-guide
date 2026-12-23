"""Checks for the code shown in published lessons. Standard library only.

- The code blocks of a lesson are the same in the three languages.
- A block whose first line is `# practice/...` is an exact copy of that file.
- A block whose first line is `# from stockroom/...` is a passage of that file,
  copied without changes.
- A text block whose first line starts with `$ python` is a console: a command
  and its real output, compared by runtime_tests/test_lessons.py.
- Each lesson links to its answer, in the answers file of the module.
"""
import re

FENCE = re.compile(r"^(`{3,}|~{3,})(\w*)[^\n]*\n(.*?)^\1 *$", re.MULTILINE | re.DOTALL)
PRACTICE = re.compile(r"# ((?:practice/|tests/)[\w./-]+|pyproject\.toml)\Z")
EXCERPT = re.compile(r"# from ([\w./-]+)\Z")
PROJECT = "stockroom/"
SUFFIXES = {"en": "", "pt-BR": ".pt-BR", "es": ".es"}


def blocks(content):
    """Return (language, code) for each fenced block, in order."""
    return [(match[2], match[3]) for match in FENCE.finditer(content.replace("\r\n", "\n"))]


def consoles(content):
    """Return (command, output) for each console block, in order."""
    found = []
    for language, code in blocks(content):
        first, _, output = code.partition("\n")
        if language == "text" and first.startswith("$ python "):
            found.append((first[2:], output))
    return found


def anchor(title):
    """Return the GitHub anchor of a heading made of plain text."""
    return re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")


def answers_path(module_id, locale):
    return f"modules/{module_id.lower()}/answers/README{SUFFIXES[locale]}.md"


def code_errors(group, contents):
    """Check one document in its three languages against each other and the files."""
    errors = []
    versions = [blocks(contents[path]) for path in group]
    for path, version in zip(group[1:], versions[1:]):
        if version != versions[0]:
            errors.append(path + ": code blocks differ from the English version")
    for language, code in versions[0]:
        first, _, body = code.partition("\n")
        match = PRACTICE.match(first)
        if match and contents.get(PROJECT + match[1], "").replace("\r\n", "\n") != code:
            errors.append(group[0] + ": block differs from " + match[1])
        match = EXCERPT.match(first)
        if match and ("\n" + body not in
                      "\n" + contents.get(PROJECT + match[1], "").replace("\r\n", "\n")
                      or not body.strip()):
            errors.append(group[0] + ": passage not found in " + match[1])
    return errors


def lesson_code_errors(manifest, contents):
    """Check every published lesson. contents maps tracked paths to their text."""
    errors = []
    for module in manifest["modules"]:
        published = [e for e in module["entries"]
                     if e["type"] == "lesson" and e["status"] == "published"]
        if not published:
            continue
        answers = {locale: answers_path(module["id"], locale) for locale in SUFFIXES}
        missing = [path for path in answers.values() if path not in contents]
        if missing:
            errors.extend(path + ": missing answers file" for path in missing)
            continue
        errors.extend(code_errors(list(answers.values()), contents))
        for locale, suffix in SUFFIXES.items():
            headings = re.findall(r"^## (.+)$", contents[answers[locale]], re.MULTILINE)
            if headings != [e["titles"][locale] for e in published]:
                errors.append(answers[locale] + ": one answer per lesson, in order, is required")
        for entry in published:
            group = [entry["localizedPaths"][locale] for locale in SUFFIXES]
            if any(path not in contents for path in group):
                continue  # reported by the curriculum validator
            errors.extend(code_errors(group, contents))
            for locale, suffix in SUFFIXES.items():
                link = f"](../answers/README{suffix}.md#{anchor(entry['titles'][locale])})"
                if link not in contents[entry["localizedPaths"][locale]]:
                    errors.append(entry["localizedPaths"][locale] + ": missing link to its answer")
    return errors
