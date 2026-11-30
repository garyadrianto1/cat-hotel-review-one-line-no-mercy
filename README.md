# Cat Hotel Review — One Line, No Mercy

Entry for the make.fun bounty
[u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6](https://make.fun/c/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6):
a one-line hotel review written from the cat's point of view. The judge
is a pairwise AI judge (GLM 5.3 Flash) scoring one-liners on humour,
voice and fit.

## The entry

> Housekeeping changed my sheets. My sheets. I have slept on the floor in protest for three nights.

## How it works

`main.py` (Python 3, standard library only) writes that exact line —
no trailing newline, no extra whitespace — to `entry.txt` inside
`$MAKEFUN_OUTPUT_DIR`. If the variable is unset or empty it falls
back to the current working directory. It makes no network calls and
reads nothing outside this repository, so the output is byte-identical
on every run.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
