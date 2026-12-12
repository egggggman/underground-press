import copy, importlib, json, os, shutil, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
V = importlib.import_module("validate_puzzle_original")


def run(fn, mutate=None):
    tmp = tempfile.mkdtemp()
    try:
        d = os.path.join(tmp, "data")
        shutil.copytree(V.D, d)
        if mutate:
            mutate(d)
        old = V.D
        V.D = d
        V.results.clear()
        fn()
        out = list(V.results)
        V.D = old
        return out
    finally:
        shutil.rmtree(tmp)


def edit(name, f):
    def m(d):
        p = os.path.join(d, name)
        j = json.load(open(p))
        f(j)
        json.dump(j, open(p, "w"))
    return m


def failed(res):
    return [n for n, ok, _ in res if not ok]


def test_clean_data_passes_everything():
    for fn in (V.crossword, V.sudoku, V.neighborhood, V.cipher):
        assert not failed(run(fn))


def test_sudoku_with_second_solution_is_caught():
    def m(j):
        j["givens"][0] = ".........".replace(".", ".")  # drop a whole row of givens -> many solutions
    assert any("exactly one solution" in n for n in failed(run(V.sudoku, edit("sudoku.json", m))))


def test_sudoku_fixture_copy_is_caught():
    def m(j):
        fx = json.load(open(os.path.join(V.F, "sudoku.json")))
        j["givens"], j["solution"] = fx["givens"], fx["solution"]
    assert any("differs from the fixture" in n for n in failed(run(V.sudoku, edit("sudoku.json", m))))


def test_neighborhood_missing_and_duplicate_words_are_caught():
    def m(j):
        j["grid"][0] = "ZZZZZZZZZZZZZZZ"
    assert any("occurs exactly once" in n or "all 16 words" in n for n in failed(run(V.neighborhood, edit("neighborhood_search.json", m))))


def test_neighborhood_wrong_message_is_caught():
    def m(j):
        r, c = j["message_cells"][0]
        row = list(j["grid"][r - 1])
        row[c - 1] = "Q"
        j["grid"][r - 1] = "".join(row)
    assert any("spells the stored message" in n for n in failed(run(V.neighborhood, edit("neighborhood_search.json", m))))


def test_neighborhood_exposed_message_is_caught():
    def m(j):
        j["grid"] = [row for row in j["grid"]]
        for i, ch in enumerate(j["message"]):
            row = list(j["grid"][i])
            row[0] = ch
            j["grid"][i] = "".join(row)
    assert any("not exposed" in n or "occurs exactly once" in n or "spells" in n for n in failed(run(V.neighborhood, edit("neighborhood_search.json", m))))


def test_cipher_mismatch_and_canal_street_are_caught():
    assert any("decoding" in n for n in failed(run(V.cipher, edit("pizza_cipher.json", lambda j: j.__setitem__("ciphertext_lines", ["PHHW PH EHORZ", "FDQDO VWUHHW"])))))
    assert any("Canal" in n for n in failed(run(V.cipher, edit("pizza_cipher.json", lambda j: j.__setitem__("plaintext_lines", ["MEET ME BELOW", "CANAL STREET"])))))


def test_crossword_wrong_letter_and_number_are_caught():
    def m(j):
        row = list(j["grid"][0])
        row[0] = "Z"
        j["grid"][0] = "".join(row)
    assert any("no accidental words" in n for n in failed(run(V.crossword, edit("crossword.json", m))))

    def m2(j):
        j["entries"][0]["number"] = 99
    assert any("standard numbering" in n for n in failed(run(V.crossword, edit("crossword.json", m2))))


def test_crossword_clue_containing_answer_is_caught():
    def m(j):
        j["entries"][0]["clue"] = "A tub is a " + j["entries"][0]["answer"]
    assert any("own answer" in n or "provenance" in n for n in failed(run(V.crossword, edit("crossword.json", m))))
