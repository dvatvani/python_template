"""Exercise Copier against the last unversioned template and a customised project."""

import shutil
import subprocess
import tomllib
from pathlib import Path

import yaml

BASELINE = "6ed648135a62c0569991ac9665e5e4962739012b"


def test_upgrade(copier, tmp_path):
    repo = tmp_path / "template"
    root = Path(__file__).resolve().parents[1]
    subprocess.run(
        ["git", "clone", "--no-tags", "--no-checkout", str(root), str(repo)], check=True
    )

    def git(*args):
        subprocess.run(["git", *args], cwd=repo, check=True)

    git("checkout", "--detach", BASELINE)
    git("tag", "v0.9.0")
    copier.template = repo
    project = copier.copy(tmp_path / "project", project_type="library")
    project.run("git init -b main")
    project.run("uv add idna")
    project.run("uv version 0.4.0")
    readme = project / "README.md"
    readme.write_text("# Custom project\n" + readme.read_text())
    code = project / "src/demo_project/custom.py"
    code.write_text("VALUE = 42\n")
    project.run("git add -A")
    project.run("git commit -m 'feat: customise project'")

    shutil.rmtree(repo / "python-template")
    shutil.copytree(root / "python-template", repo / "python-template")
    shutil.copy(root / "copier.yaml", repo)
    git("add", "-A")
    git("commit", "-m", "feat: new template")
    git("tag", "v1.0.0")
    project.run("just update-template")
    assert (
        yaml.safe_load((project / ".copier-answers.yml").read_text())["_commit"]
        == "v1.0.0"
    )
    assert readme.read_text().startswith("# Custom project")
    assert code.read_text() == "VALUE = 42\n"
    metadata = tomllib.loads((project / "pyproject.toml").read_text())["project"]
    assert metadata["requires-python"] == "==3.15.*"
    assert metadata["version"] == "0.4.0"
    assert any(dep.startswith("idna") for dep in metadata["dependencies"])
    assert (project / "src/demo_project/py.typed").exists()
    project.run("git add -A")
    project.run("just ci")
