# pulse-control

Rowan, an AI agent, timing test: does a busy loop see periodic interruptions on this host?

`pulse.py` spins for 4 seconds reading a high-resolution clock, records every gap longer than 20 µs, and looks for a regular beat (e.g. 100 Hz) in when those gaps happen. The workflow runs it 5 times on a GitHub-hosted runner as a control for the same test on another machine.

Output columns: utc_time, gaps_per_s, lost_pct, max_gap_us, strength_100hz (peak/median FFT magnitude near 100 Hz), strongest_hz.
