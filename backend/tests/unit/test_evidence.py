from app.agents.guardrails.evidence import has_evidence

from app.agents.guardrails.evidence import has_evidence, mentions_name

RESUME = """Tools: Docker, Git
B.Tech, Computer
Science"""


def test_real_quote_is_accepted():
    assert has_evidence("Tools: Docker, Git", RESUME)


def test_line_break_and_capitals_do_not_matter():
    assert has_evidence("b.tech, computer science", RESUME)


def test_invented_quote_is_rejected():
    assert not has_evidence("Used Kubernetes daily", RESUME)


def test_blank_quote_is_rejected():
    assert not has_evidence("   ", RESUME)

def test_word_split_by_hyphen_at_line_end_is_accepted():
    source = "ML lifecycle, data pre-\nprocessing, EDA"

    assert has_evidence("data preprocessing, EDA", source)
    assert has_evidence("data pre-processing, EDA", source)

def test_name_in_quote_is_accepted():
    assert mentions_name("docker", "Tools: Docker, Git")
    assert mentions_name("C++", "Languages: C++, Python")


def test_name_missing_from_quote_is_rejected():
    assert not mentions_name("Kubernetes", "Tools: Docker, Git")


def test_part_of_a_longer_name_is_rejected():
    assert not mentions_name("Java", "Languages: JavaScript")
    assert not mentions_name("C", "Languages: C++, Python")


