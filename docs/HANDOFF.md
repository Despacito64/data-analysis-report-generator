# HANDOFF.md: current task and continuation

Updated: 2026-12-07 by Claude Code

## Current task
Review preparation. D-053 (narration rounding) and D-054 (filter row count, new demo video) are on `shivam` with a pull request to `main`.

## State
- `uv run pytest -q`: 332 passed; `uv run ruff check .` clean (2026-12-07). `CONTRACT_VERSION` 0.2.0.
- D-055 is committed locally, not pushed. A candidate demo is in `~/ubuntu-sandbox/demo-v3/demo_v3.mp4`; the owner decides whether it replaces `docs/demo_video.mp4`.
- Planner model for runs and the demo: `qwen3:4b-instruct` (`config.yaml` and the freeze manifest still say `qwen3:4b`).
- Results (one run per question): replanning on 10/20 (84 calls, 29 min); replanning off 18/20 (42 calls, 12 min); recovery suite 12/12.
- Local only, not tracked: `docs/report/`, `docs/Technical-Review-Deck.pptx`, `docs/P_S.md`. The deck has the owner's hand edits; edit it in place rather than rebuilding.

## Next steps
1. Owner reviews and merges the pull request.
2. Owner checks the deck's card colours (solid orange since the last hand save; some headings are hard to read) and plays the embedded video on slide 6.
3. Open items: paper claim-checking sentence does not mention rounding; paper Lessons paragraph rewrite proposed, not applied.

## Open questions
- Upstream identity of `qwen3:4b-instruct` was not verified beyond `ollama show`.
- README setup lines still say `qwen3:4b` in places that mirror `config.yaml`.

## How to run
- Evaluation: `uv run python evaluation/run_agent_eval.py --mode real --repeats 1 --model qwen3:4b-instruct --run-id <id>` (add `--max-replans 0` for no replanning)
- Paper assets: `uv run python scripts/make_report_assets.py --main <R1 dir> --noreplan <R2 dir> --ceiling docs/report/generated/ceiling_check_fixed.json --spike docs/report/generated/spike_fixed_summary.csv`, then `tectonic -X compile main.tex` in `docs/report`
- Charts: `uv run python scripts/generate_metrics_charts.py`
- Deck: `uv run --with python-pptx python scripts/build_technical_ppt.py --template "<path>/askMNIT_SmritiStyle.pptx" --out docs/Technical-Review-Deck.pptx`
- Tests: `uv run pytest -q`
