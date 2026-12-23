# First-to-Pass Even-Square Sum

Entry for the make.fun bounty
[u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c).

`main.py` (Python 3.13, standard library only) reads one line of
space-separated integers and writes the sum of the squares of the even
integers as a single decimal number; odd integers are ignored.

Grader layout: the test line is the only file in `/input` (`<id>.in`) and
the answer is written to `/output/<id>.out`. With no file in `/input` the
program reads standard input and writes standard output instead.

Odd tokens are skipped by their last digit, so integers of up to 1,000
digits that are odd are never parsed; even ones are parsed with Python's
big integers and squared exactly. Inputs of up to 500,000 integers /
5,000,000 bytes run well inside the time limits.

## Run

```sh
python3 main.py < input.txt
# e.g. "1 2 3 4 -6 0" -> 56
```

## License

MIT — see `LICENSE`.
