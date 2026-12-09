from unittest.mock import AsyncMock, Mock

import pytest

from paperscraper.citations.entity import Researcher
from paperscraper.citations.entity import researcher as researcher_module


@pytest.fixture
def researcher_without_papers(monkeypatch):
    orcid = "0000-0003-4221-6988"
    author_id = "2174975981"
    author_name = "Juan M. Galeazzi"
    orcid_lookup = Mock(return_value=author_name)
    author_lookup = Mock(return_value=(author_id, author_name))
    papers_lookup = AsyncMock(return_value=[])
    monkeypatch.setattr(researcher_module, "orcid_to_author_name", orcid_lookup)
    monkeypatch.setattr(researcher_module, "author_name_to_ssaid", author_lookup)
    monkeypatch.setattr(researcher_module, "get_papers_for_author", papers_lookup)

    researcher = Researcher(orcid)
    orcid_lookup.assert_called_once_with(orcid)
    author_lookup.assert_called_once_with(author_name)
    assert researcher.result.orcid == orcid
    assert researcher.result.ssaid == int(author_id)
    assert researcher.result.name == author_name
    yield researcher
    papers_lookup.assert_awaited_once_with(author_id)
