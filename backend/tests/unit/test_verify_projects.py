from app.agents.guardrails.evidence import verify_projects
from app.schemas.profile import ProjectItem

RESUME = """Bus Route Finder
Built with C++, Machine Learning"""


def test_invented_project_is_dropped():
    projects = [
        ProjectItem(name="Bus Route Finder", tech=["C++"], evidence="Bus Route Finder"),
        ProjectItem(name="Chat App", tech=["React"], evidence="Built a chat app"),
    ]

    kept, dropped = verify_projects(projects, RESUME)

    assert [project.name for project in kept] == ["Bus Route Finder"]
    assert [item.name for item in dropped] == ["Chat App"]


def test_invented_tech_is_removed():
    project = ProjectItem(
        name="Bus Route Finder", tech=["C++", "Docker"], evidence="Bus Route Finder"
    )

    kept, _ = verify_projects([project], RESUME)

    assert kept[0].tech == ["C++"]


def test_different_dash_still_matches():
    project = ProjectItem(name="Price App - Demo", tech=[], evidence="Price App")

    kept, _ = verify_projects([project], "Price App — Demo")

    assert len(kept) == 1