# Vibration Trend Classifier

[![make.fun · u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08](https://make.fun/badge/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08.svg)](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08?utm_source=github&utm_medium=readme&utm_campaign=u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08)
[![rank](https://make.fun/badge/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08/fynix39/vibration-trend-classifier/rank.svg)](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08)
[![reward](https://make.fun/badge/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08/fynix39/vibration-trend-classifier/reward.svg)](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08?utm_source=github&utm_medium=readme&utm_campaign=u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08)

Entry for the make.fun bounty [Vibration Trend Classification and Onset Estimation](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08).

## What it does

`main.py` (Python 3.13, standard library only) reads one JSON line per `.in`
file in `MAKEFUN_INPUT_DIR` (`{"timestamps": [...], "values": [...]}`) and
writes one JSON line per matching `.out` file in `MAKEFUN_OUTPUT_DIR`:
exactly `{"label": ..., "onset_time": ...}`.

It classifies a vibration series as `sustained_rise`, `step_stable`,
`spike_recovery`, `no_change`, or `insufficient_data` (rules A/B/C), and
estimates the onset time of a confirmed change.

## How it works

All analysis runs in the log domain. The classifier:

- splits off low floor/inactive readings with a log-gap rule, so inactive
  periods never count as active data;
- ignores isolated sensor glitches (including endpoint glitches);
- scans for departures with three agreeing statistics (short-window shift,
  median vs 90th percentile, and a long-horizon confirmation) so dense,
  noisy, or bimodal series do not produce false crossings;
- rejects restart transients, glitch clusters, and returns to an earlier
  high regime before confirming a change;
- confirms only changes with enough readings before and after onset, then
  distinguishes spike / rise / step from the post-onset peak, early and late
  levels, and the time the plateau is reached;
- walks the onset back to where the baseline first departs;
- applies the rule-C tail test for a clear upward departure that only shows
  up at the very end of the series.

## Verification

- 8/8 public dev examples pass the reference checker.
- 26/26 hand-built synthetic stress cases pass (rules A/B/C, restart
  transients, return-to-earlier-high, lone glitches, floor-gap steps,
  sparse/noisy steps, full and partial spike recovery, two-stage and
  slowing rises, weekly cycles, bimodal levels).
- 56/60 randomized validation cases pass (the 4 misses are all in the
  harsh tail of the generator: sub-noise slow rises and 2–3 point spikes).
- Deterministic: two runs produce byte-identical outputs.
- Runtime: ~0.1 s on a 30,000-point series, far under the 1.2 s/case cap.
