from slugkit import make_unique, slugify


def test_lowercases_and_joins_words_with_hyphens():
    assert slugify("Hello World") == "hello-world"


def test_drops_accents():
    assert slugify("Crème brûlée") == "creme-brulee"


def test_returns_the_slug_when_it_is_free():
    assert make_unique("hello", set()) == "hello"


def test_appends_the_first_free_suffix():
    assert make_unique("hello", {"hello", "hello-2"}) == "hello-3"
