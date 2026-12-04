# Workload vs Performance

Computing Systems – Individual Assignment, Mission 3 (Option 1: *Does workload affect performance?*)

## What it does

`workload_test.py` runs one task (create a list of N random whole numbers and sort it) at several workload sizes. For each size it:

- runs the task 5 times and records the time of every run (min, mean, max and standard deviation)
- runs it once more while tracking memory, and records the peak memory used by the task
- compares each size with the smallest size ("Size x" and "Time x")

Results are printed in the terminal and saved to `results.csv`.

## Environment used

- Device: <!-- e.g. HP Pavilion laptop -->
- Operating system: Windows <!-- version -->
- Python: <!-- version -->
- Run **locally** on my own device (not a cloud or browser environment).

## How to run

1. Install Python 3 from https://www.python.org/downloads/ (no extra packages are needed; only the standard library is used).
2. Open Command Prompt or PowerShell in this folder.
3. Run with the default sizes (100,000 / 500,000 / 1,000,000 / 2,000,000):

   ```
   python workload_test.py
   ```

4. Or choose your own sizes:

   ```
   python workload_test.py 100000 1000000 5000000
   ```

For consistent results: plug in the charger, close other apps, and don't use the computer while it runs.

## Files

| File | Purpose |
|------|---------|
| `workload_test.py` | The program (the artefact) |
| `results.csv` | Results from my run on my device |
| `README.md` | This file |
