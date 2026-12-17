# TODO

## Phase A: Repo structure

- [x] 1. **Packaging metadata.** Add `[project]` (name, version, requires-python, dependencies) and a build backend to `pyproject.toml`.
- [x] 2. **`src/` layout.** `git mv sudoku_solver src/sudoku_solver`, install with `pip install -e .`, remove the `pythonpath` line from the pytest config, and confirm tests pass.
- [ ] 2a. Write test_cli.py.

- Import cli from sudoku_solver.cli.
- Write a small helper or fixture that does monkeypatch.setattr(sys, "argv", ["sudoku-solver", *args]) and calls cli(). All the tests share it.
- PUZZLES in conftest already points at tests/puzzles/, so reuse it for the happy-path tests.

Tests
1. Solves a valid puzzle: use the 9x9 file. Assert the return value is 0, stdout matches the contents of sudoku_9x9_solved.txt, and stderr is empty. Normalise the whitespace if the board's __str__ formatting differs from the file.
2. Solves the 4x4: the same test, parametrised over both sizes with pytest.mark.parametrize.
3. Missing file: the return value is 1, stderr contains Error:, and stdout is empty.
4. Malformed puzzle: write a file to tmp_path with a bad row, such as the wrong length or an invalid character. Assert 1 and that stderr contains Error:. Check what init_board actually raises first, so you pick a case that triggers BoardError.
5. Valid but unsolved: write a nearly empty valid board to tmp_path. Assert 1, that the partial board is on stdout, and that stderr mentions the failure. This one covers your new is_solved branch.
6. --debug flag: run it on a valid puzzle and assert the debug log lines show up. Because logging.basicConfig writes to stderr, use capsys.readouterr().err, or caplog if that behaves better. Watch for a quirk: basicConfig does nothing if the root logger already has handlers, which pytest sets up. If this test is flaky, that's why. You could drop the test or pass force=True in basicConfig.
7. No arguments: argparse calls sys.exit(2), so use pytest.raises(SystemExit) and assert excinfo.value.code == 2.

Checks when you're done
- Run uv run pytest -q tests/test_cli.py.
- Break something on purpose, for example by changing return 1 to return 0 in the unsolved branch. Confirm that test 5 fails, then undo the change.
- Nothing in these tests should use real puzzles or sample data. The files in tests/puzzles/ and the tmp_path files are all synthetic.

- [ ] 3. **Optional dependency groups.** Add `dev`, `gui` and `vision` under `[project.optional-dependencies]`. Leave them empty or minimal for now.
- [ ] 4. **Separate core from front ends.** Move `board`, `pencil`, `strategies`, `solve` into `core/`; turn `__main__.py` into a thin CLI (`cli.py`). Keep the public imports in `__init__.py` working. Confirm the CLI output is unchanged on both sample puzzles.
- [ ] 5. **Lint, format, type-check.** Configure ruff and mypy in `pyproject.toml`, fix what they flag. Optional: pre-commit.
- [ ] 6. **Housekeeping.** Add a LICENSE, extend `.gitignore` (venv, build, dist, egg-info), add install/dev sections to the README.

## Phase B: Pygame GUI

Install with the `gui` extra. Decision still open: Pygame (recommended) vs Tkinter.

- [ ] 7. **Window and empty grid.** Open a window and draw a blank grid sized from a loaded `Board`.
- [ ] 8. **Image assets.** Create or collect digit images, small candidate digits, and cell backgrounds (given, solved, highlighted, selected) in `src/sudoku_solver/gui/assets/`.
- [ ] 9. **Render a puzzle.** Draw a loaded puzzle, 4x4 first, then 9x9.
- [ ] 10. **Select a cell.** Map mouse position to a (row, col) and highlight it.
- [ ] 11. **Show candidates.** Draw each cell's pencil marks as small images.
- [ ] 12. **Step button.** Apply one strategy and highlight the cells it changed. Reuse the information behind the CLI `--debug` output.
- [ ] 13. **Tests for GUI state.** Test selection and stepping logic without opening a window.
- [ ] 14. **Entry point.** Add a GUI launch command or CLI flag and update the README.

## Phase C: Photo input

Install with the `vision` extra (OpenCV, NumPy, a digit recognizer).

- [ ] 15. **Load and threshold.** Read an image, convert to grayscale, threshold it. Adaptive thresholding handles uneven lighting.
- [ ] 16. **Find the grid.** Detect the largest square contour and perspective-warp it flat. Homography.
- [ ] 17. **Split into cells.** Cut the warped grid into N x N crops and clean the borders.
- [ ] 18. **Recognize digits.** Start with Tesseract on each crop; stretch goal is a small CNN trained on a digit dataset.
- [ ] 19. **Hand off to the solver.** Write the result in the existing plain-text puzzle format and run it through the solver.
