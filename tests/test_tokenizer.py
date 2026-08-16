from app.regex_matchers import (
    tokenize_pattern,
    single_match,
    match_pattern,
    find_all_matches,
)


def test_tokenize_pattern_basic():
    assert tokenize_pattern("abc") == ["a", "b", "c"]


def test_tokenize_pattern_escape():
    assert tokenize_pattern(r"\d+") == [r"\d", "+"]


def test_tokenize_pattern_character_class():
    assert tokenize_pattern("[abc]") == ["[abc]"]


def test_tokenize_pattern_group():
    assert tokenize_pattern("(cat|dog)") == [
        {"options": [["c", "a", "t"], ["d", "o", "g"]]}
    ]


def test_single_match_literal():
    assert single_match("a", "a")
    assert not single_match("a", "b")


def test_single_match_digit():
    assert single_match(r"\d", "5")
    assert not single_match(r"\d", "x")


def test_single_match_word():
    assert single_match(r"\w", "_")
    assert single_match(r"\w", "a")
    assert not single_match(r"\w", "-")


def test_single_match_character_class():
    assert single_match("[abc]", "b")
    assert not single_match("[abc]", "x")


def test_match_pattern_finds_substring():
    assert match_pattern("hello world", "world") == "world"


def test_match_pattern_start_anchor():
    assert match_pattern("hello world", "^hello") == "hello"
    assert match_pattern("hello world", "^world") is None


def test_match_pattern_end_anchor():
    assert match_pattern("hello world", "world$") == "world"
    assert match_pattern("hello world", "hello$") is None


def test_match_pattern_quantifiers():
    assert match_pattern("aaab", "a+b") == "aaab"
    assert match_pattern("ab", "a?b") == "ab"
    assert match_pattern("aaab", "a*b") == "aaab"


def test_match_pattern_group():
    assert match_pattern("I have a cat", "(cat|dog)") == "cat"
    assert match_pattern("I have a dog", "(cat|dog)") == "dog"


def test_find_all_matches():
    assert find_all_matches(
        "cat dog cat",
        "cat"
    ) == ["cat", "cat"]


def test_find_all_matches_multiple_digits():
    assert find_all_matches(
        "a1 b2 c3",
        r"\d"
    ) == ["1", "2", "3"]


def test_find_all_matches_anchored():
    assert find_all_matches(
        "cat cat",
        "^cat"
    ) == ["cat"]


def test_find_all_matches_quantifier():
    assert find_all_matches(
        "aa bb aaa",
        "a+"
    ) == ["aa", "aaa"]