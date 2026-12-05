"""Unit tests for ENCODE-Bio-Bench deterministic grader."""

from encode_bench.grading import extract_answer, grade_response

CELLS = ["K562", "HepG2", "GM12878", "IMR-90", "HeLa-S3"]


def test_exact_answer_line():
    resp = "H3K4me3 and H3K27ac are strongest in HepG2.\nANSWER: HepG2"
    g = grade_response(resp, "HepG2", CELLS)
    assert g["correct"] is True
    assert g["reward"] == 1.0
    assert g["predicted"] == "HepG2"


def test_markdown_bold_and_alias():
    resp = "After checking elongation marks:\n**ANSWER**: IMR90"
    assert extract_answer(resp, CELLS) == "IMR-90"


def test_last_answer_wins():
    resp = "Initially thought ANSWER: K562\nOn closer inspection:\nANSWER: HeLa-S3"
    assert extract_answer(resp, CELLS) == "HeLa-S3"


def test_memory_fallback_flag():
    resp = "ALB is a classic liver gene.\nANSWER: HepG2"
    g = grade_response(resp, expected_answer="K562", valid_choices=CELLS, canonical_cell="HepG2")
    assert g["correct"] is False
    assert g["memory_fallback"] is True


def test_unparseable_returns_zero():
    g = grade_response("I cannot determine the cell line.", "K562", CELLS)
    assert g["correct"] is False
    assert g["parsed"] is False
    assert g["reward"] == 0.0
