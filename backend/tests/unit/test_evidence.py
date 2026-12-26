from app.agents.guardrails.evidence import has_evidence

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