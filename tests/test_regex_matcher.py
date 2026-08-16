from app.regex_matchers import (
    single_match,
    match_pattern,
    find_all_matches,
)


def test_single_match_literal():
    assert single_match("a", "a")
    assert not single_match("a", "b")


def test_single_match_digit():
    assert single_match(r"\d", "5")
    assert single_match(r"\d", "0")
    assert not single_match(r"\d", "a")


def test_single_match_word():
    assert single_match(r"\w", "a")
    assert single_match(r"\w", "7")
    assert single_match(r"\w", "_")
    assert not single_match(r"\w", "-")


def test_single_match_character_class():
    assert single_match("[abc]", "a")
    assert single_match("[abc]", "c")
    assert not single_match("[abc]", "x")


def test_single_match_negated_character_class():
    assert single_match("[^abc]", "x")
    assert not single_match("[^abc]", "a")


def test_single_match_dot():
    assert single_match(r".", "a")
    assert single_match(r".", " ")
    assert not single_match(r".", "\n")


def test_match_pattern_literal():
    assert match_pattern("hello world", "hello") == "hello"
    assert match_pattern("hello world", "world") == "world"
    assert match_pattern("hello world", "missing") is None


def test_match_pattern_start_anchor():
    assert match_pattern("hello world", "^hello") == "hello"
    assert match_pattern("hello world", "^world") is None


def test_match_pattern_end_anchor():
    assert match_pattern("hello world", "world$") == "world"
    assert match_pattern("hello world", "hello$") is None


def test_match_pattern_both_anchors():
    assert match_pattern("hello", "^hello$") == "hello"
    assert match_pattern("hello world", "^hello$") is None


def test_match_pattern_plus():
    assert match_pattern("aaab", "a+b") == "aaab"
    assert match_pattern("ab", "a+b") == "ab"
    assert match_pattern("b", "a+b") is None


def test_match_pattern_question_mark():
    assert match_pattern("ab", "a?b") == "ab"
    assert match_pattern("b", "a?b") == "b"
    assert match_pattern("ac", "a?b") is None


def test_match_pattern_star():
    assert match_pattern("aaab", "a*b") == "aaab"
    assert match_pattern("ab", "a*b") == "ab"
    assert match_pattern("b", "a*b") == "b"


def test_match_pattern_group():
    assert match_pattern("I have a cat", "(cat|dog)") == "cat"
    assert match_pattern("I have a dog", "(cat|dog)") == "dog"
    assert match_pattern("I have a bird", "(cat|dog)") is None


def test_find_all_matches_literal():
    assert find_all_matches(
        "cat dog cat",
        "cat"
    ) == ["cat", "cat"]


def test_find_all_matches_digit():
    assert find_all_matches(
        "a1 b2 c3",
        r"\d"
    ) == ["1", "2", "3"]


def test_find_all_matches_quantifier():
    assert find_all_matches(
        "aa bb aaa",
        "a+"
    ) == ["aa", "aaa"]


def test_find_all_matches_anchored():
    assert find_all_matches(
        "cat cat",
        "^cat"
    ) == ["cat"]