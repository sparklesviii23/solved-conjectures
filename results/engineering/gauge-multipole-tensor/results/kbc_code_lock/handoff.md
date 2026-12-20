# KBC-Net evaluation
Vlad-Andrei Pomirleanu

The goal is to test every criterion in src/kbc/criteria.py on the fixed splits. The comparisons use the archived reference measurements. Each ablation uses the first seed only. The results apply to the measured runs on the Apple M4 Pro.

The test suite passed. A1 and A6 failed. The evidence is in ../log_kbc_verdicts.txt and ../kbc_*.json. The original memory estimate had a duplicate unit conversion. The corrected estimate has no effect on the measured peak.

Run `./reproduce_kbc.sh` from the project root with the pinned packages. Use a separate copy to retain the original timing results. The next test is a paired comparison across additional seeds for each ablation.
