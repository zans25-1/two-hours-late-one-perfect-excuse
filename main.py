"""Two Hours Late, One Perfect Excuse.

Candidates considered:
1. Sorry boss, my smart alarm heard me ask for five more minutes in my
   sleep and gave me twenty-four of them.
2. Sorry, boss - I set three alarms, my cat slept on all three phones,
   and I woke up as her heated mattress two hours later.
3. Boss, sorry: my building's fire drill ended, but the elevator queue,
   my neighbour's lost keys and my own locked door formed a two-hour sequel.
4. Sorry boss, I dreamed I was already at work, attended two meetings,
   and only woke when dream-you asked why I was in pyjamas.
5. Sorry boss - my toddler hid my phone in her toy oven, set it to
   'cake', and it baked silently for two hours.

Rubric: specific scene + one twist + plausible voice + funny on first
read + not a stock excuse. Candidate 1 wins: the snooze everyone knows,
escalated by exact arithmetic (24 x 5 minutes = the full two hours),
in a flustered text-to-boss voice.
"""

import os

LINE = (
    "Boss, sorry, just woke up \u2014 my alarm heard sleep-me mumble "
    "'five more minutes' and, being supportive, granted twenty-four in a row."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
