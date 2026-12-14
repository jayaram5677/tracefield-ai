# Tracefield AI
[Open the live lab](https://tracefield-ai-jayaram.vercel.app/)

Can context uncover account takeovers missed by a failed-login rule? Tracefield fits a one-class histogram anomaly detector in Python and runs inference locally in the browser. All data is simulated.

## Reproduce
Run `python3 train.py` with Python 3.10+ using only the standard library. Open index.html in a browser. Edit dashboard.html for UI changes and regenerate. Run `python3 -m unittest` for checks.

## Two-minute demo
1. Choose Rule only. A successful session after at least five failures triggers review. It catches 11 of 24 incidents with two false alarms.
2. Choose Rule + anomaly model at nine bits. Recall rises from 46% to 67%, but precision drops from 85% to 76%. Five more incidents cost eight extra investigations.
3. Select Model only hits. Inspect one case and explain why the device, shift or region merits verification. Record a decision, then reveal the label. Reviews persist in this browser. Export review saves every session as JSON.
4. Raise the threshold. Inspect missed incidents and discuss the cost of missed compromise versus analyst capacity.

## Model and limits
Seed 5677 generates 5,000 benign training sessions and 400 independent evaluation sessions with 24 simulated takeovers. For each feature value, Python estimates (count + 1) / (training size + distinct values). The score sums negative base-two log probabilities. A rare combination earns more bits. Labels never enter scoring. The model assumes independent features and one common workforce profile. Travel, shift changes and correlated features can cause false alarms. Nine bits is an illustrative cutoff. Tuning on this sample makes it exploratory. Real deployment would require separate time-based validation, representative logs, drift checks and analyst review. No live accounts are connected.
