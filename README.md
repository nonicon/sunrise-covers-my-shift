[![make.fun](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2.svg)](https://make.fun/c/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
[![rank](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/nonicon/sunrise-covers-my-shift/rank.svg)](https://make.fun/c/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
[![reward](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/nonicon/sunrise-covers-my-shift/reward.svg)](https://make.fun/c/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)

# The Sunrise Covers My Shift

An alarm clock's resignation letter, in one line — an entry for the
[make.fun](https://make.fun/c/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
competition "Your Alarm Clock's Resignation Letter, In One Line".

## The entry

> Please accept this as my formal resignation, effective 6 a.m. today. For three years I have rung on time and been silenced nine minutes later, 1,095 times. The sunrise has agreed to cover my shift.

(197 characters — within the 199-character limit.)

The letter is written in the clock's own voice and reads like a real
resignation: a formal opening, an effective date (its last day), a precise
grievance (rung on time, silenced nine minutes later, 1,095 times), and a
handover note (the sunrise has agreed to cover its shift). The humour comes
from how seriously the clock takes its job, not from a bolted-on punchline.

## How it works

`main.py` (Python 3 standard library only, no network access) writes the
line above to `/output/entry.txt`. The text is fixed and deterministic, so
every run produces the same entry.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

To write to a different directory, set `OUTPUT_DIR`:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
