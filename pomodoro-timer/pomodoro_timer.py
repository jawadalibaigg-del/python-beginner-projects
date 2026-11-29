"""
Pomodoro Timer
==============

A simple productivity timer based on the Pomodoro Technique:
work in focused 25-minute blocks, take a short 5-minute break,
and after every 4 work blocks take a longer 15-minute break.

Run it with:
    python pomodoro_timer.py

Or try a quick demo (a few seconds per block) with:
    python pomodoro_timer.py --demo

You can also set your own times (in minutes):
    python pomodoro_timer.py --work 50 --short-break 10 --long-break 30 --cycles 2
"""

import argparse
import sys
import time


def format_time(total_seconds):
    """Turn a number of seconds into a 'MM:SS' string.

    Example: format_time(150) -> '02:30'
    """
    minutes = total_seconds // 60
    seconds = total_seconds % 60
    return f"{minutes:02d}:{seconds:02d}"


def countdown(total_seconds, label):
    """Count down from total_seconds to zero, printing the time left.

    The '\\r' at the start of the print moves the cursor back to the
    beginning of the line, so the same line is updated every second
    instead of printing a new line each time.
    """
    remaining = total_seconds
    while remaining > 0:
        print(f"\r{label}: {format_time(remaining)} left", end="", flush=True)
        time.sleep(1)
        remaining -= 1
    print(f"\r{label}: 00:00 - done!{' ' * 20}")


def get_positive_number(prompt, default):
    """Ask the user for a number; return the default if they just press Enter.

    Keeps asking until the user types a positive number (or nothing).
    """
    while True:
        answer = input(f"{prompt} [{default}]: ").strip()
        if answer == "":
            return default
        try:
            value = float(answer)
            if value <= 0:
                print("Please enter a number bigger than 0.")
                continue
            return value
        except ValueError:
            print("That is not a number. Try again.")


def run_pomodoro(work_seconds, short_break_seconds, long_break_seconds, cycles):
    """Run the full Pomodoro session: work blocks and breaks.

    After every 4th work block the break is a long break, otherwise
    it is a short break. Returns the number of work blocks completed.
    """
    completed = 0
    for cycle in range(1, cycles + 1):
        print(f"\n--- Pomodoro {cycle} of {cycles} ---")
        print("Focus! No phone, no distractions. Work now.")
        countdown(work_seconds, "Work")
        completed += 1
        print("\a")  # ring the terminal bell

        if cycle == cycles:
            break  # session finished: no break after the last block

        if cycle % 4 == 0:
            print("Great work! Time for a LONG break.")
            countdown(long_break_seconds, "Long break")
        else:
            print("Work block done! Time for a short break.")
            countdown(short_break_seconds, "Short break")
        print("\a")

    return completed


def parse_args(argv):
    """Read command-line options (all optional)."""
    parser = argparse.ArgumentParser(description="A simple Pomodoro timer.")
    parser.add_argument("--work", type=float, default=None,
                        help="work block length in minutes")
    parser.add_argument("--short-break", type=float, default=None,
                        help="short break length in minutes")
    parser.add_argument("--long-break", type=float, default=None,
                        help="long break length in minutes")
    parser.add_argument("--cycles", type=int, default=None,
                        help="number of work blocks in the session")
    parser.add_argument("--demo", action="store_true",
                        help="quick demo: 3-second work blocks, 2 cycles")
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)

    if args.demo:
        print("Pomodoro Timer - DEMO MODE (a few seconds per block)")
        completed = run_pomodoro(work_seconds=3, short_break_seconds=2,
                                 long_break_seconds=2, cycles=2)
    else:
        print("=" * 40)
        print("  POMODORO TIMER - stay focused!")
        print("=" * 40)
        work = args.work if args.work is not None else get_positive_number(
            "Work block length in minutes", 25)
        short_break = args.short_break if args.short_break is not None \
            else get_positive_number("Short break length in minutes", 5)
        long_break = args.long_break if args.long_break is not None \
            else get_positive_number("Long break length in minutes", 15)
        cycles = args.cycles if args.cycles is not None else int(
            get_positive_number("Number of work blocks", 4))

        print(f"\nPlan: {cycles} work blocks of {work:g} min, "
              f"short breaks of {short_break:g} min, "
              f"long break of {long_break:g} min after every 4 blocks.")
        input("Press Enter to start your first work block...")
        completed = run_pomodoro(
            work_seconds=int(work * 60),
            short_break_seconds=int(short_break * 60),
            long_break_seconds=int(long_break * 60),
            cycles=cycles)

    print(f"\nSession complete! You finished {completed} focused work block(s).")
    print("Well done - take a proper rest now.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\n\nTimer stopped. See you next session!")
        sys.exit(0)
