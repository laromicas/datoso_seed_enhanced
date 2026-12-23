"""The 2.0 definition: golden files, and a whole run with no network."""
from pathlib import Path

from datoso.testing import check_definition, golden, run_offline

from datoso_seed_enhanced.seed import SEED

TESTS = Path(__file__).parent


def test_definition():
    assert check_definition(SEED) == []


def test_golden(update_golden):
    assert golden(SEED, TESTS / 'golden', update=update_golden) == []


def test_run(tmp_path):
    run = run_offline(SEED, TESTS / 'fixtures' / 'fetch', tmp_path)
    assert (run.fetched.result, run.processed.exit_code) == ('ok', 0)
    assert run.placed == [
        'Consoles/Nintendo/Game Boy/Enhanced Colors/Nintendo - Game Boy - Enhanced Colors (2025-05-17).dat',
        'Consoles/Nintendo/Super Nintendo Entertainment System/Enhanced Colors/Nintendo - Super Famicom - Enhanced Colors (2025-03-31).dat',
        'Consoles/Nintendo/Super Nintendo Entertainment System/MSU1/Nintendo - Super Famicom - MSU1 (2024-07-25).dat',
    ]
