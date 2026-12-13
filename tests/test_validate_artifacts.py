"""Checks for the structure-doc and lesson-file checks in scripts/validate-artifacts.py.

references/project-structure.md is where AGENTS.md sends agents for the directory
tree, so every top-level entry git tracks must be named in it. Each test builds a
throwaway git repo, so nothing here depends on this checkout's own layout.

Run: uv run --with pytest pytest -q tests/
"""

import importlib.util
import subprocess
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SCRIPT = REPO / "scripts" / "validate-artifacts.py"

spec = importlib.util.spec_from_file_location("validate_artifacts", SCRIPT)
validate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validate)


def make_repo(root, files, doc):
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    for name in files:
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("x\n", encoding="utf-8")
    (root / "references").mkdir(exist_ok=True)
    (root / "references" / "project-structure.md").write_text(doc, encoding="utf-8")
    subprocess.run(["git", "-C", str(root), "add", "-A"], check=True)


def test_every_named_entry_passes_and_exempt_files_need_no_line(tmp_path):
    make_repo(tmp_path, ["README.md", "scripts/run.py", ".gitignore", "LICENSE"],
              "README.md\nscripts/\nreferences/\n")
    problems, checked = validate.check_structure_doc(tmp_path)
    assert problems == []
    assert checked == 3


def test_an_unnamed_tracked_entry_fails_and_names_it(tmp_path):
    make_repo(tmp_path, ["README.md", "tools/helper.sh", "SECURITY.md"], "README.md\nreferences/\n")
    problems, _ = validate.check_structure_doc(tmp_path)
    assert len(problems) == 2
    assert any("'tools'" in p for p in problems)
    assert any("'SECURITY.md'" in p for p in problems)


def test_an_untracked_entry_is_ignored(tmp_path):
    make_repo(tmp_path, ["README.md"], "README.md\nreferences/\n")
    (tmp_path / "scratch").mkdir()
    (tmp_path / "scratch" / "notes.txt").write_text("x\n", encoding="utf-8")
    problems, _ = validate.check_structure_doc(tmp_path)
    assert problems == []


def test_outside_a_git_checkout_the_check_is_skipped(tmp_path):
    (tmp_path / "references").mkdir()
    (tmp_path / "references" / "project-structure.md").write_text("nothing\n", encoding="utf-8")
    (tmp_path / "unnamed").mkdir()
    assert validate.check_structure_doc(tmp_path) == ([], 0)


def test_a_folder_inside_another_checkout_is_skipped(tmp_path):
    make_repo(tmp_path, ["README.md", "inner/references/project-structure.md", "inner/stuff/a.txt"],
              "README.md\nreferences/\ninner\n")
    assert validate.check_structure_doc(tmp_path / "inner") == ([], 0)


# The lesson-file check: a rewrite that empties a lesson must fail validation,
# since the link check passes as long as the file merely exists.

WHOLE_LESSON = "---\nid: {id}\ncategory: agents\nstatus: {status}\n---\n\n# Title\n\nBody.\n"


def write_lesson(root, name, text):
    path = root / "lessons" / "agents" / f"{name}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def test_whole_lessons_pass(tmp_path, monkeypatch):
    monkeypatch.setattr(validate, "REPO_ROOT", tmp_path)
    write_lesson(tmp_path, "a", WHOLE_LESSON.format(id="a", status="active"))
    write_lesson(tmp_path, "b", WHOLE_LESSON.format(id='"b"', status="superseded"))
    assert validate.check_lesson_files() == ([], 2)


def test_a_truncated_or_mislabelled_lesson_fails(tmp_path, monkeypatch):
    monkeypatch.setattr(validate, "REPO_ROOT", tmp_path)
    write_lesson(tmp_path, "cut", "Related: [[a]]\n")
    write_lesson(tmp_path, "wrong-id", WHOLE_LESSON.format(id="other", status="active"))
    write_lesson(tmp_path, "no-title", "---\nid: no-title\nstatus: active\n---\nBody.\n")
    write_lesson(tmp_path, "draft", WHOLE_LESSON.format(id="draft", status="draft"))
    problems, checked = validate.check_lesson_files()
    assert checked == 4
    assert len(problems) == 4
    for name in ("cut.md", "wrong-id.md", "no-title.md", "draft.md"):
        assert any(name in p for p in problems), name


def test_no_lessons_folder_skips_the_check(tmp_path, monkeypatch):
    monkeypatch.setattr(validate, "REPO_ROOT", tmp_path)
    assert validate.check_lesson_files() == ([], 0)
