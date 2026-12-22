from src.text_stats import word_counts, dedupe

def test_word_counts_normal_sentence():
    assert word_counts("data data data python python sql") == {
        "data": 3,
        "python": 2,
        "sql": 1,
    }


def test_word_counts_empty_sentence():
    assert word_counts("") == {}


def test_word_counts_tie():
    assert word_counts("sql python sql python") == {"sql": 2, "python": 2}

def test_dedupe_keeps_order():
    assert dedupe(["python", "sql", "python", "data", "sql", "python"]) == [
        "python",
        "sql",
        "data",
    ]