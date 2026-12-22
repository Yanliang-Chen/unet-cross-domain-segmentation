#!/usr/bin/env bash
# Everything after the frozen protocol: source runs, warm-start choice, adaptation, scoring.
# Safe to restart: finished runs, checkpoints and scores are kept. Usage: bash benchmark/run_all.sh
set -e
PY=.venv/Scripts/python.exe
CORE="fda minent_mmd dacs"
mkdir -p runs/benchmark32
$PY -m scripts.run_matrix
$PY -m benchmark.score register-source
$PY -m benchmark.score run --pool source_only --scenarios source_val
$PY -m benchmark.uda train --algorithm continue_source --scenario all --lams 0
bash benchmark/run_scenario.sh clinicdb $CORE minent advent dann mmd bnm mcc meanteacher
for s in etis colondb polypgen far; do bash benchmark/run_scenario.sh $s $CORE; done
for s in clinicdb etis colondb polypgen far far_split polypdb; do
  $PY -m benchmark.uda train --algorithm dacs_nopaste --scenario $s --lams 0.5
  $PY -m benchmark.uda train --algorithm dacs --scenario $s --lams 0.5 1
done
for s in clinicdb far; do $PY -m benchmark.uda train --algorithm dacs_noweight --scenario $s --lams 0.5; done
for pool in source_only uda_continue_source uda_dacs uda_dacs_nopaste uda_dacs_noweight; do
  $PY -m benchmark.score run --pool $pool
done
