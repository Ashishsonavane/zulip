"""Benchmarks for zerver.lib.mention — mention parsing utilities."""

import pytest

from zerver.lib.mention import (
    possible_mentions,
    possible_user_group_mentions,
    user_mention_matches_wildcard,
)


SHORT_CONTENT = "Hello @**John Doe** and @**Jane Smith**, please review this."

LONG_CONTENT = (
    "Hey @**Alice|123**, @**Bob|456**, and @**Charlie|789** — "
    "we also need @*engineering* and @*design* teams. "
    "Also cc @**Dave**, @**Eve**, @**Frank**, @**Grace**, @**Heidi**, "
    "@**Ivan**, @**Judy**, @all for visibility. "
) * 10

NO_MENTIONS_CONTENT = (
    "This is a regular message with no mentions at all. "
    "Just some plain text that should be processed quickly."
) * 20


@pytest.mark.benchmark
def test_possible_mentions_short():
    possible_mentions(SHORT_CONTENT)


@pytest.mark.benchmark
def test_possible_mentions_long():
    possible_mentions(LONG_CONTENT)


@pytest.mark.benchmark
def test_possible_mentions_no_mentions():
    possible_mentions(NO_MENTIONS_CONTENT)


@pytest.mark.benchmark
def test_possible_user_group_mentions():
    possible_user_group_mentions(LONG_CONTENT)


@pytest.mark.benchmark
def test_wildcard_matching():
    for wildcard in ["all", "everyone", "stream", "notawildcard"]:
        user_mention_matches_wildcard(wildcard)
