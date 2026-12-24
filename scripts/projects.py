"""Checks for the published projects. Standard library only.

Each project has a page with fixed sections and a separate solution page. The
code shown in both comes from the files of the project, as in the lessons.
"""
import posixpath
import re

from scripts.lesson_code import FENCE, SUFFIXES, code_errors, consoles

SECTIONS = {
    "en": ("Objective", "Level", "Prerequisites", "Scenario", "Requirements", "Getting started",
           "Check your work", "Rubric", "Extensions", "Navigation"),
    "pt-BR": ("Objetivo", "Nível", "Pré-requisitos", "Cenário", "Requisitos", "Como começar",
              "Confira seu trabalho", "Rubrica", "Extensões", "Navegação"),
    "es": ("Objetivo", "Nivel", "Prerrequisitos", "Escenario", "Requisitos", "Cómo empezar",
           "Comprueba tu trabajo", "Rúbrica", "Extensiones", "Navegación"),
}
SOLUTION = {
    "en": ("Solution", ("The solution", "Expected result", "Decisions", "Extensions", "Navigation")),
    "pt-BR": ("Solução", ("A solução", "Resultado esperado", "Decisões", "Extensões", "Navegação")),
    "es": ("Solución", ("La solución", "Resultado esperado", "Decisiones", "Extensiones", "Navegación")),
}
LEVEL = {"junior": "Junior", "mid-level": "Mid-level", "senior": "Senior"}
GUIDE = {"en": "README.md", "pt-BR": "docs/localized/README.pt-BR.md",
         "es": "docs/localized/README.es.md"}
ROW = "[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)"
LINK = re.compile(r"\[[^\[\]\n]+\]\(([^()\s]+)\)")


def published_projects(manifest):
    return [entry for module in manifest["modules"] for entry in module["entries"]
            if entry["type"] == "project" and entry["status"] == "published"]


def solution_path(entry, locale):
    folder = posixpath.dirname(entry["localizedPaths"][locale])
    return f"{folder}/solution/README{SUFFIXES[locale]}.md"


def sections(content):
    """Return the text before the first section, the names and the bodies."""
    prose = FENCE.sub("FENCE", content.replace("\r\n", "\n"))
    head, *parts = re.split(r"^## ", prose, flags=re.MULTILINE)
    parts = [part.partition("\n") for part in parts]
    return head, tuple(name for name, _, _ in parts), [body.strip() for _, _, body in parts]


def page_errors(path, content, title, expected, links):
    head, names, bodies = sections(content)
    errors = []
    if head != f"# {title}\n\n{ROW}\n\n":
        errors.append(path + ": title and languages are required")
    if names != expected or not all(bodies):
        return errors + [path + ": sections missing, empty or out of order"]
    folder = posixpath.dirname(path)
    targets = {posixpath.normpath(posixpath.join(folder, t)) for t in LINK.findall(bodies[-1])}
    if not set(links) <= targets:
        errors.append(path + ": navigation without a required link")
    return errors


def project_errors(manifest, contents):
    """Check every published project. contents maps tracked paths to their text."""
    errors = []
    for entry in published_projects(manifest):
        slug = entry["id"].split(".", 1)[1]
        group = [entry["localizedPaths"][locale] for locale in SUFFIXES]
        solutions = [solution_path(entry, locale) for locale in SUFFIXES]
        missing = [path for path in group + solutions if path not in contents]
        if missing:
            errors += [path + ": missing project page" for path in missing]
            continue
        errors += code_errors(group, contents) + code_errors(solutions, contents)
        for locale, path, solution in zip(SUFFIXES, group, solutions):
            title = entry["titles"][locale]
            errors += page_errors(path, contents[path], title, SECTIONS[locale],
                                  [GUIDE[locale], solution])
            errors += page_errors(solution, contents[solution], f"{title}: {SOLUTION[locale][0]}",
                                  SOLUTION[locale][1], [GUIDE[locale], path])
            _, names, bodies = sections(contents[path])
            if names == SECTIONS[locale]:
                if bodies[0] != entry["objectives"][locale][0]:
                    errors.append(path + ": objective mismatch")
                if LEVEL[entry["recommendedSeniority"]] not in bodies[1]:
                    errors.append(path + ": the level must name the recommended seniority")
                if len(re.findall(r"^\|", bodies[7], re.MULTILINE)) < 5:
                    errors.append(path + ": the rubric needs a table with three criteria or more")
        command = f"python practice/check.py m09/{slug}"
        if command not in contents[group[0]]:
            errors.append(group[0] + ": missing the command of the checker")
        if command + " --solution" not in [c for c, _ in consoles(contents[solutions[0]])]:
            errors.append(solutions[0] + ": missing the checked result of the solution")
    return errors
