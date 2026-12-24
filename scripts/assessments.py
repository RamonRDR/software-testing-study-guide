"""Data, checks and pages of the assessments (ADR-0006). Standard library only.

The JSON files in assessments/ are the source. The pages in quizzes/,
challenges/ and interviews/ are written from them, so do not edit the pages:

    python -m scripts.assessments           compare the pages with the data
    python -m scripts.assessments --write   write the pages again
"""
import json
import posixpath
import re
import sys

from scripts.lesson_code import SUFFIXES
from scripts.validate import ROOT

FOLDER = "assessments"
KINDS = ("quizzes", "challenges", "questions", "mocks")
LEVELS = ("junior", "mid-level", "senior")
SLUGS = {"junior": "junior", "mid-level": "mid", "senior": "senior"}
DIFFICULTIES = ("easy", "medium", "hard")
PER_LEVEL = {"quizzes": 12, "challenges": 4, "questions": 8, "mocks": 1}
MINUTES = {"junior": 30, "mid-level": 45, "senior": 60}
PREFIX = {"quizzes": "quiz", "challenges": "challenge", "questions": "question", "mocks": "mock"}
COMMON = {"id", "seniority", "difficulty", "lessons"}
FIELDS = {
    "quizzes": COMMON | {"type", "prompt", "answer", "explanation"},
    "challenges": COMMON | {"title", "exercise", "statement", "explanation"},
    "questions": COMMON | {"question", "answer", "rubric"},
    "mocks": COMMON | {"stages"},
}
OPTIONAL = {"quizzes": {"code", "options", "check"}, "challenges": set(),
            "questions": {"code"}, "mocks": set()}
STAGE = {"title", "minutes", "prompt", "answer", "rubric"}
GUIDE = {"en": "README.md", "pt-BR": "docs/localized/README.pt-BR.md",
         "es": "docs/localized/README.es.md"}
LEVEL_NAMES = {"junior": "Junior", "mid-level": "Mid-level", "senior": "Senior"}
WORDS = {
    "en": {
        "answers": "Answers", "answer": "Answer", "question": "Question", "guide": "Guide",
        "back": "Back to the questions", "navigation": "Navigation", "lesson": "Lesson",
        "level": "Level", "difficulty": "Difficulty", "stage": "Stage", "minutes": "minutes",
        "easy": "easy", "medium": "medium", "hard": "hard", "why": "Why",
        "true": "True", "false": "False", "tf": "True or false?", "rubric": "Rubric",
        "solution": "Solution", "how": "How to use",
        "text": "Write the exact text, with the same capital letters and spaces.",
        "folder": "Your work goes in {start}. Check it from the `stockroom` folder:",
        "scale": "Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).",
        "open": "Other answers can be as good. Use the rubric to judge what yours has.",
        "how-quizzes": "Answer the 12 questions before you open the answers. The comparison is exact: "
                       "the letter, true or false, or the same text. A result does not certify a "
                       "level. It shows which lessons to read again.",
        "how-challenges": "In each challenge you write tests. The checker requires that they pass on the "
                          "correct code and fail on each planted defect. To catch all of them does not "
                          "prove that the suite is complete.",
        "how-questions": "Answer aloud, in two or three minutes, before you open the answers. Then judge "
                         "yourself with the rubric. Nobody else and no program grades you.",
        "how-mocks": "Reserve {minutes} minutes, with a clock and no other material. Do the stages in "
                     "order, and stop each one when its time ends. If you can, ask a person to read the "
                     "questions. Judge yourself only at the end.",
    },
    "pt-BR": {
        "answers": "Respostas", "answer": "Resposta", "question": "Questão", "guide": "Guia",
        "back": "Voltar às perguntas", "navigation": "Navegação", "lesson": "Aula",
        "level": "Nível", "difficulty": "Dificuldade", "stage": "Etapa", "minutes": "minutos",
        "easy": "fácil", "medium": "média", "hard": "difícil", "why": "Por quê",
        "true": "Verdadeiro", "false": "Falso", "tf": "Verdadeiro ou falso?", "rubric": "Rubrica",
        "solution": "Solução", "how": "Como usar",
        "text": "Escreva o texto exato, com as mesmas letras maiúsculas e os mesmos espaços.",
        "folder": "Seu trabalho fica em {start}. Confira a partir da pasta `stockroom`:",
        "scale": "Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).",
        "open": "Outras respostas podem ser tão boas quanto esta. Use a rubrica para avaliar o que a sua tem.",
        "how-quizzes": "Responda às 12 questões antes de abrir as respostas. A comparação é exata: a "
                       "letra, verdadeiro ou falso, ou o mesmo texto. Um resultado não certifica um "
                       "nível. Ele mostra quais aulas reler.",
        "how-challenges": "Em cada desafio, você escreve testes. O verificador exige que eles passem no "
                          "código correto e falhem em cada defeito plantado. Encontrar todos não prova que "
                          "a suíte está completa.",
        "how-questions": "Responda em voz alta, em dois ou três minutos, antes de abrir as respostas. "
                         "Depois, avalie-se com a rubrica. Ninguém mais e nenhum programa dá a nota.",
        "how-mocks": "Reserve {minutes} minutos, com um relógio e sem outro material. Faça as etapas em "
                     "ordem e pare cada uma quando o tempo acabar. Se puder, peça a uma pessoa que leia as "
                     "perguntas. Avalie-se só no fim.",
    },
    "es": {
        "answers": "Respuestas", "answer": "Respuesta", "question": "Pregunta", "guide": "Guía",
        "back": "Volver a las preguntas", "navigation": "Navegación", "lesson": "Lección",
        "level": "Nivel", "difficulty": "Dificultad", "stage": "Etapa", "minutes": "minutos",
        "easy": "fácil", "medium": "media", "hard": "difícil", "why": "Por qué",
        "true": "Verdadero", "false": "Falso", "tf": "¿Verdadero o falso?", "rubric": "Rúbrica",
        "solution": "Solución", "how": "Cómo usar",
        "text": "Escribe el texto exacto, con las mismas mayúsculas y los mismos espacios.",
        "folder": "Tu trabajo va en {start}. Compruébalo desde la carpeta `stockroom`:",
        "scale": "Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).",
        "open": "Otras respuestas pueden ser igual de buenas. Usa la rúbrica para valorar lo que tiene la tuya.",
        "how-quizzes": "Responde a las 12 preguntas antes de abrir las respuestas. La comparación es "
                       "exacta: la letra, verdadero o falso, o el mismo texto. Un resultado no certifica "
                       "un nivel. Muestra qué lecciones conviene releer.",
        "how-challenges": "En cada desafío escribes pruebas. El verificador exige que pasen con el código "
                          "correcto y que fallen con cada defecto plantado. Detectarlos todos no demuestra "
                          "que la suite esté completa.",
        "how-questions": "Responde en voz alta, en dos o tres minutos, antes de abrir las respuestas. "
                         "Después, evalúate con la rúbrica. Nadie más y ningún programa pone la nota.",
        "how-mocks": "Reserva {minutes} minutos, con un reloj y sin otro material. Haz las etapas en orden "
                     "y detén cada una cuando se acabe su tiempo. Si puedes, pide a una persona que lea las "
                     "preguntas. Evalúate solo al final.",
    },
}


def localized_errors(value, where, many=False):
    """A text, or a list of texts, in the three languages."""
    if not isinstance(value, dict) or set(value) != set(SUFFIXES):
        return [where + ": the three languages are required"]
    if many:
        if not all(isinstance(v, list) and v for v in value.values()):
            return [where + ": a list is required"]
        if len({len(v) for v in value.values()}) != 1:
            return [where + ": different length between languages"]
    texts = [t for v in value.values() for t in (v if many else [v])]
    if not all(isinstance(t, str) and t.strip() and t == t.strip() for t in texts):
        return [where + ": empty text or spaces around it"]
    code = [re.findall(r"`[^`\n]+`", t) for t in ([value[k] for k in SUFFIXES] if not many else [])]
    if code and any(sorted(c) != sorted(code[0]) for c in code[1:]):
        return [where + ": different code between languages"]
    return []


def quiz_errors(quiz, where):
    errors = []
    kind, answer = quiz["type"], quiz["answer"]
    if kind == "choice":
        options = quiz.get("options", [])
        if [o.get("id") for o in options] != list("abcd"):
            return [where + ": four options, a to d, are required"]
        for option in options:
            errors += localized_errors(option.get("text"), f"{where} {option['id']}")
        if answer not in list("abcd"):
            errors.append(where + ": the answer must be an option")
    elif "options" in quiz:
        errors.append(where + ": only a choice has options")
    if kind == "boolean" and not isinstance(answer, bool):
        errors.append(where + ": the answer must be true or false")
    if kind == "text" and not (isinstance(answer, str) and answer and answer == answer.strip()
                               and "\n" not in answer):
        errors.append(where + ": the answer must be one line of text")
    if kind not in ("choice", "boolean", "text"):
        errors.append(where + ": unknown type")
    check = quiz.get("check")
    if ("code" in quiz or kind == "text") and check is None:
        errors.append(where + ": code needs a check")
    if check is not None and (set(check) != {"code", "output"}
                              or not all(isinstance(v, str) for v in check.values())):
        errors.append(where + ": a check has code and output")
    return errors


def data_errors(kind, data, lessons, exercises):
    """Check one file. lessons holds the IDs of the published lessons."""
    if set(data) != {"schemaVersion", kind} or data["schemaVersion"] != 1:
        return [f"{kind}: unknown format"]
    errors = []
    expected = [f"{PREFIX[kind]}-{SLUGS[level]}" + (f"-{number:02}" if kind != "mocks" else "")
                for level in LEVELS for number in range(1, PER_LEVEL[kind] + 1)]
    if [record.get("id") for record in data[kind]] != expected:
        return [f"{kind}: IDs or order mismatch"]
    for record in data[kind]:
        where = record["id"]
        if not FIELDS[kind] <= set(record) <= FIELDS[kind] | OPTIONAL[kind]:
            errors.append(where + ": missing or unknown field")
            continue
        level = record["seniority"]
        if level not in LEVELS or not where.startswith(f"{PREFIX[kind]}-{SLUGS[level]}"):
            errors.append(where + ": wrong seniority")
        if record["difficulty"] not in DIFFICULTIES:
            errors.append(where + ": wrong difficulty")
        if not record["lessons"] or not set(record["lessons"]) <= lessons:
            errors.append(where + ": a published lesson is required")
        if kind == "quizzes":
            errors += localized_errors(record["prompt"], where + " prompt")
            errors += localized_errors(record["explanation"], where + " explanation")
            errors += quiz_errors(record, where)
        if kind == "challenges":
            for field in ("title", "statement", "explanation"):
                errors += localized_errors(record[field], f"{where} {field}")
            if record["exercise"] not in exercises:
                errors.append(where + ": unknown exercise")
        if kind == "questions":
            errors += localized_errors(record["question"], where + " question")
            errors += localized_errors(record["answer"], where + " answer")
            errors += localized_errors(record["rubric"], where + " rubric", many=True)
        if kind == "mocks":
            for number, stage in enumerate(record["stages"], 1):
                name = f"{where} stage {number}"
                if not STAGE <= set(stage) <= STAGE | {"code"}:
                    errors.append(name + ": missing or unknown field")
                    continue
                for field in ("title", "prompt", "answer"):
                    errors += localized_errors(stage[field], f"{name} {field}")
                errors += localized_errors(stage["rubric"], name + " rubric", many=True)
            if sum(stage.get("minutes", 0) for stage in record["stages"]) != MINUTES[level]:
                errors.append(where + f": the stages must take {MINUTES[level]} minutes")
    return errors


def bullet(items):
    return "\n".join("- " + item for item in items)


def python(code):
    return "```python\n" + code.rstrip("\n") + "\n```"


class Page:
    """One page in one language, written block by block."""

    def __init__(self, locale, title, path, titles):
        self.words, self.locale, self.folder = WORDS[locale], locale, posixpath.dirname(path)
        self.titles = titles
        self.blocks = ["# " + title, "[English](README.md) · [Português](README.pt-BR.md) · "
                                     "[Español](README.es.md)"]

    def add(self, *blocks):
        self.blocks += blocks

    def link(self, text, target):
        return f"[{text}]({posixpath.relpath(target, self.folder)})"

    def facts(self, record):
        words = self.words
        return (f"`{record['id']}` · {words['difficulty']}: {words[record['difficulty']]}")

    def lessons(self, record):
        links = [self.link(self.titles[i][self.locale]["title"], self.titles[i][self.locale]["path"])
                 for i in record["lessons"]]
        return f"**{self.words['lesson']}:** " + ", ".join(links)

    def text(self):
        return "\n\n".join(self.blocks) + "\n"


def quiz_answer(quiz, page):
    if quiz["type"] == "choice":
        text = next(o["text"][page.locale] for o in quiz["options"] if o["id"] == quiz["answer"])
        return f"{quiz['answer']}) {text}"
    if quiz["type"] == "boolean":
        return page.words["true" if quiz["answer"] else "false"]
    return f"`{quiz['answer']}`"


def quiz_blocks(quizzes, page, answers):
    words = page.words
    for number, quiz in enumerate(quizzes, 1):
        heading = f"## {words['question']} {number}"
        page.add(heading, page.facts(quiz), quiz["prompt"][page.locale])
        answers.add(heading, f"**{words['answer']}:** {quiz_answer(quiz, answers)}",
                    quiz["explanation"][page.locale], answers.lessons(quiz))
        if "code" in quiz:
            page.add(python(quiz["code"]))
        if quiz["type"] == "choice":
            page.add(bullet(f"{o['id']}) {o['text'][page.locale]}" for o in quiz["options"]))
        else:
            page.add(words["tf" if quiz["type"] == "boolean" else "text"])


def rubric(record, answers):
    words = answers.words
    return [f"**{words['rubric']}.** {words['scale']}", bullet(record["rubric"][answers.locale])]


def question_blocks(questions, page, answers):
    level = None
    for number, question in enumerate(questions, 1):
        if question["seniority"] != level:
            level = question["seniority"]
            page.add("## " + LEVEL_NAMES[level])
            answers.add("## " + LEVEL_NAMES[level])
        heading = f"### {page.words['question']} {number}"
        page.add(heading, page.facts(question), question["question"][page.locale])
        if "code" in question:
            page.add(python(question["code"]))
        answers.add(heading, question["question"][page.locale], question["answer"][page.locale],
                    *rubric(question, answers), answers.lessons(question))


def challenge_blocks(challenges, page, answers, files):
    level = None
    for number, challenge in enumerate(challenges, 1):
        if challenge["seniority"] != level:
            level = challenge["seniority"]
            page.add("## " + LEVEL_NAMES[level])
            answers.add("## " + LEVEL_NAMES[level])
        heading = f"### {number}. {challenge['title'][page.locale]}"
        base = f"stockroom/practice/{challenge['exercise']}"
        start = page.link(f"`practice/{challenge['exercise']}/start`", base + "/start")
        page.add(heading, page.facts(challenge), challenge["statement"][page.locale],
                 page.words["folder"].format(start=start),
                 f"```bash\npython practice/check.py {challenge['exercise']}\n```")
        answers.add(heading, challenge["explanation"][page.locale])
        solutions = sorted(p for p in files if p.startswith(base + "/solution/") and p.endswith(".py"))
        answers.add(*(python(files[path]) for path in solutions))
        answers.add(answers.lessons(challenge))


def mock_blocks(mock, page, answers):
    words = page.words
    for number, stage in enumerate(mock["stages"], 1):
        heading = (f"## {words['stage']} {number}: {stage['title'][page.locale]} "
                   f"({stage['minutes']} {words['minutes']})")
        page.add(heading, stage["prompt"][page.locale])
        if "code" in stage:
            page.add(python(stage["code"]))
        answers.add(heading, stage["answer"][page.locale], *rubric(stage, answers))
    answers.add(answers.lessons(mock))


def pages(entry, data, titles, files):
    """Return {path: text} for one entry of M11, with its answers."""
    slug = entry["id"].split(".", 1)[1]
    found = {}
    for locale, suffix in SUFFIXES.items():
        path = entry["localizedPaths"][locale]
        answers_path = f"{posixpath.dirname(path)}/answers/README{suffix}.md"
        title, words = entry["titles"][locale], WORDS[locale]
        page = Page(locale, title, path, titles)
        answers = Page(locale, f"{title}: {words['answers']}", answers_path, titles)
        kind = ("quizzes" if slug.startswith("quiz-") else "mocks" if slug.startswith("mock-")
                else "challenges" if slug == "challenges" else "questions")
        records = data[kind][kind]
        if kind in ("quizzes", "mocks"):
            level = next(k for k, v in SLUGS.items() if v == slug.split("-", 1)[1])
            records = [record for record in records if record["seniority"] == level]
            page.add(f"**{words['level']}:** {LEVEL_NAMES[level]}")
            how = words["how-" + kind].format(minutes=MINUTES[level])
        else:
            how = words["how-" + kind]
        page.add(f"**{words['how']}.** {how}")
        if kind in ("questions", "mocks"):
            answers.add(words["open"])
        if kind == "quizzes":
            quiz_blocks(records, page, answers)
        elif kind == "questions":
            question_blocks(records, page, answers)
        elif kind == "challenges":
            challenge_blocks(records, page, answers, files)
        else:
            page.add(f"{page.facts(records[0])}")
            mock_blocks(records[0], page, answers)
        page.add("## " + words["navigation"], page.link(words["guide"], GUIDE[locale]) + " · "
                 + page.link(words["answers"], answers_path))
        answers.add("## " + words["navigation"], answers.link(words["guide"], GUIDE[locale]) + " · "
                    + answers.link(words["back"], path))
        found[path], found[answers_path] = page.text(), answers.text()
    return found


def lesson_titles(manifest):
    return {entry["id"]: {locale: {"title": entry["titles"][locale],
                                   "path": entry["localizedPaths"][locale]} for locale in SUFFIXES}
            for module in manifest["modules"] for entry in module["entries"]
            if entry["type"] == "lesson" and entry["status"] == "published"}


def exercises(contents):
    return {name for path, text in contents.items()
            if re.fullmatch(r"stockroom/practice/m\d\d/defects\.json", path)
            for name in json.loads(text)["exercises"]}


def load(contents):
    return {kind: json.loads(contents[f"{FOLDER}/{kind}.json"]) for kind in KINDS
            if f"{FOLDER}/{kind}.json" in contents}


def assessment_errors(manifest, contents):
    """Check the data and the pages. contents maps tracked paths to their text."""
    data, titles = load(contents), lesson_titles(manifest)
    errors = []
    for kind, value in data.items():
        errors += data_errors(kind, value, set(titles), exercises(contents))
    published = [entry for module in manifest["modules"] for entry in module["entries"]
                 if entry["type"] == "assessment" and entry["status"] == "published"]
    if errors or not published:
        return errors
    if set(data) != set(KINDS):
        return ["published assessments need their four data files"]
    for entry in published:
        for path, text in pages(entry, data, titles, contents).items():
            if contents.get(path, "").replace("\r\n", "\n") != text:
                errors.append(path + ": run python -m scripts.assessments --write")
    return errors


def main(arguments):
    manifest = json.loads((ROOT / "curriculum/manifest.json").read_text(encoding="utf-8"))
    contents = {path.relative_to(ROOT).as_posix(): path.read_text(encoding="utf-8")
                for pattern in ("assessments/*.json", "stockroom/practice/m*/defects.json",
                                "stockroom/practice/m11/**/*.py", "quizzes/**/*.md",
                                "challenges/**/*.md", "interviews/**/*.md")
                for path in ROOT.glob(pattern)}
    if arguments == ["--write"]:
        data, titles = load(contents), lesson_titles(manifest)
        errors = [error for kind, value in data.items()
                  for error in data_errors(kind, value, set(titles), exercises(contents))]
        for entry in manifest["modules"][11]["entries"] if not errors else []:
            slug = entry["id"].split(".", 1)[1]
            kind = {"quiz": "quizzes", "mock": "mocks", "challenges": "challenges",
                    "technical": "questions"}[slug.split("-")[0]]
            if kind in data:
                for path, text in pages(entry, data, titles, contents).items():
                    (ROOT / path).parent.mkdir(parents=True, exist_ok=True)
                    (ROOT / path).write_text(text, encoding="utf-8", newline="\n")
    else:
        errors = assessment_errors(manifest, contents)
    for error in errors:
        print(error, file=sys.stderr)
    print(f"Assessments: {len(errors)} errors.")
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
