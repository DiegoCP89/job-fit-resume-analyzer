import pytest

from app.repositories.skill_repository import SkillRepository


@pytest.fixture
def repository():
    return SkillRepository()


def test_get_skill_returns_data_for_known_skill(repository):
    skill = repository.get_skill("docker")

    assert skill == {"category": "DevOps"}


def test_get_skill_returns_none_for_unknown_skill(repository):
    skill = repository.get_skill("golang")

    assert skill is None


def test_get_skill_is_case_sensitive(repository):
    # Documents current behavior: lookups only match lowercase keys.
    skill = repository.get_skill("Python")

    assert skill is None
