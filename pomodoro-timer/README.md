# Pomodoro Timer

A simple productivity timer based on the **Pomodoro Technique**: work in focused
25-minute blocks, take a short 5-minute break, and after every 4 work blocks
take a longer 15-minute break.

## Features

- Custom work / short-break / long-break lengths (just press Enter for defaults)
- A long break automatically after every 4th work block
- Live countdown display that updates on one line (`MM:SS`)
- Terminal bell (`\a`) when a block ends, so you notice even if you look away
- `--demo` mode: runs a whole session in a few seconds so you can try it fast
- Clean exit with `Ctrl+C` — no ugly error message

## How to run

```bash
python pomodoro_timer.py
```

Try a quick demo:

```bash
python pomodoro_timer.py --demo
```

Or set your own times (in minutes):

```bash
python pomodoro_timer.py --work 50 --short-break 10 --long-break 30 --cycles 2
```

## Example session

```
========================================
  POMODORO TIMER - stay focused!
========================================
Work block length in minutes [25]:
Short break length in minutes [5]:
Long break length in minutes [15]:
Number of work blocks [4]:

Plan: 4 work blocks of 25 min, short breaks of 5 min, long break of 15 min after every 4 blocks.
Press Enter to start your first work block...

--- Pomodoro 1 of 4 ---
Focus! No phone, no distractions. Work now.
Work: 24:59 left
```

## What I learned

- The `time` module: `time.sleep(1)` pauses the program for one second
- `\r` (carriage return) and `flush=True` to update one line in place
- `while` loops and `for` loops with `range()`
- Functions with parameters and return values
- Input validation with `try / except ValueError`
- `argparse` for friendly command-line options
- The modulo operator `%` to detect every 4th block (`cycle % 4 == 0`)
- Handling `KeyboardInterrupt` so `Ctrl+C` exits gracefully
