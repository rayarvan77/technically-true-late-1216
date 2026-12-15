# Technically True: The Late Excuse Open

![make.fun](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80.svg)
![rank](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/rayarvan77/technically-true-late-1216/rank.svg)
![reward](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/rayarvan77/technically-true-late-1216/reward.svg)

An entry for the [make.fun](https://make.fun) bounty
"Technically True: The Late Excuse Open": a program that writes one
line, at most 180 characters, excusing a late arrival with a claim
that is literally true.

## The line

> Sorry I'm late: since yesterday I've travelled 1.6 million miles
> around the Sun, and you're cross about the final ten minutes.

## Why it is true

Earth moves along its orbit at roughly 29.78 kilometres per second.
Multiply by the 86,400 seconds in a day and the planet — together
with everyone standing on it, punctual or otherwise — covers about
2.57 million kilometres in twenty-four hours. In miles that is
about 1.6 million. So the traveller in the excuse really has made
that journey since yesterday; the only part anyone is annoyed about
is the last ten minutes, which were admittedly walked at a more
human pace.

No traffic was invented, no alarm clock was blamed, and no star was
asked to testify. The excuse is simply the commute, reported at
full scale.

## Running it

`main.py` uses only the Python 3.13 standard library. It checks the
line against the one-line, 180-character gate, writes it to
`/output/entry.txt`, and prints it:

```sh
python3 main.py
```

The output is deterministic: the same line, every run, arriving
exactly as late as intended.
