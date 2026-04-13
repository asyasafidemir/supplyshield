from app.parser import parse_requirement_line, parse_requirements_file


def test_parse_pinned_dependency():
    dep = parse_requirement_line("flask==3.0.3")
    assert dep is not None
    assert dep.name == "flask"
    assert dep.operator == "=="
    assert dep.version == "3.0.3"


def test_parse_unpinned_dependency():
    dep = parse_requirement_line("requests")
    assert dep is not None
    assert dep.name == "requests"
    assert dep.operator is None
    assert dep.version is None


def test_ignore_comment_line():
    dep = parse_requirement_line("# comment")
    assert dep is None


def test_parse_requirements_file():
    deps = parse_requirements_file("samples/vulnerable_project/requirements.txt")
    assert len(deps) == 4