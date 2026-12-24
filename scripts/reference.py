"""Checks for the published reference categories. Standard library only.

Each category has a fixed number of entries, and each entry has the same four
fields, in the same order: purpose, signature, example and lesson. Every
example is a passage of a file of Stockroom or a console with its real output,
so nothing in the reference is typed by hand.
"""
import posixpath
import re

from scripts.lesson_code import EXCERPT, FENCE, PRACTICE, SUFFIXES, blocks, code_errors, consoles

LABELS = {
    "en": ("Purpose", "Signature", "Example", "Lesson", "Run the examples", "Navigation"),
    "pt-BR": ("Finalidade", "Assinatura", "Exemplo", "Aula", "Executar os exemplos", "Navegação"),
    "es": ("Finalidad", "Firma", "Ejemplo", "Lección", "Ejecutar los ejemplos", "Navegación"),
}
GUIDE = {"en": "README.md", "pt-BR": "docs/localized/README.pt-BR.md",
         "es": "docs/localized/README.es.md"}
LINK = re.compile(r"\[[^\[\]\n]+\]\(([^()\s]+)\)")
CODE = re.compile(r"`[^`\n]+`")


def published_references(manifest):
    return [entry for module in manifest["modules"] for entry in module["entries"]
            if entry["type"] == "reference-category" and entry["status"] == "published"]


def entry_pattern(locale):
    purpose, signature, example, lesson = LABELS[locale][:4]
    return re.compile(
        rf"\*\*{purpose}:\*\* (?P<purpose>\S[^\n]*)\n\n"
        rf"\*\*{signature}:\*\* (?P<signature>`[^`\n]+`[^\n]*)\n\n"
        rf"\*\*{example}:\*\*(?: [^\n]+)?\n\nFENCE\n\n"
        rf"\*\*{lesson}:\*\* (?P<lesson>[^\n]+)")


def page_errors(entry, locale, content, lessons):
    """Check one page. lessons holds the paths of the published lessons in this language."""
    path = entry["localizedPaths"][locale]
    folder = posixpath.dirname(path)
    row = " · ".join(
        f"[{name}]({posixpath.basename(entry['localizedPaths'][loc])})"
        for name, loc in (("English", "en"), ("Português", "pt-BR"), ("Español", "es")))
    prose = FENCE.sub("FENCE", content.replace("\r\n", "\n"))
    head, *sections = re.split(r"^## ", prose, flags=re.MULTILINE)
    errors = []
    if not re.fullmatch(re.escape(f"# {entry['titles'][locale]}\n\n{row}\n\n")
                        + r"[^#\s][^\n]*\n\n", head):
        errors.append(path + ": title, languages and one introduction line are required")
    sections = [section.partition("\n\n") for section in sections]
    names = [name for name, _, _ in sections]
    if len(set(names)) != len(names) or names[-2:] != list(LABELS[locale][4:]):
        errors.append(path + ": repeated entry, or missing final sections")
    if len(names) != entry["targetEntries"] + 2:
        errors.append(path + f": {entry['targetEntries']} entries are required")
    pattern = entry_pattern(locale)
    for name, _, body in sections[:-2]:
        match = pattern.fullmatch(body.strip("\n"))
        if not match:
            errors.append(f"{path}: {name}: fields missing or out of order")
            continue
        targets = [posixpath.normpath(posixpath.join(folder, target))
                   for target in LINK.findall(match["lesson"])]
        if not targets or not set(targets) <= lessons:
            errors.append(f"{path}: {name}: link to a published lesson is required")
    if sections:
        targets = [posixpath.normpath(posixpath.join(folder, target))
                   for target in LINK.findall(sections[-1][2])]
        if GUIDE[locale] not in targets:
            errors.append(path + ": missing link to the guide")
    return errors


def reference_errors(manifest, contents):
    """Check every published category. contents maps tracked paths to their text."""
    errors = []
    lessons = {locale: {entry["localizedPaths"][locale] for module in manifest["modules"]
                        for entry in module["entries"]
                        if entry["type"] == "lesson" and entry["status"] == "published"}
               for locale in SUFFIXES}
    for entry in published_references(manifest):
        group = [entry["localizedPaths"][locale] for locale in SUFFIXES]
        if any(path not in contents for path in group):
            continue  # reported by the curriculum validator
        errors.extend(code_errors(group, contents))
        for locale, path in zip(SUFFIXES, group):
            errors.extend(page_errors(entry, locale, contents[path], lessons[locale]))
        names = [[CODE.findall(line) for line in re.findall(r"^## .+$", contents[path], re.MULTILINE)]
                 for path in group]
        if any(other != names[0] for other in names[1:]):
            errors.append(group[0] + ": entries differ between languages")
        for _, code in blocks(contents[group[0]]):
            first = code.partition("\n")[0]
            if not (first.startswith("$ python ") or PRACTICE.match(first) or EXCERPT.match(first)):
                errors.append(f"{group[0]}: example without a source: {first}")
        if not consoles(contents[group[0]]):
            errors.append(group[0] + ": no command runs the examples")
    return errors
