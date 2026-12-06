#!/usr/bin/env python3
"""One Line, 2027

An entry for the make.fun competition
"One Line, 2027"
(u-coral-puffin-64-5894-one-line-2027-20187d89).

Running this program prints one line about 2027. The prediction
flips the one ritual where humans still prove themselves to machines:
the CAPTCHA. The joke is not that the test gets harder — it is that
the human gets less sure, and hesitates. One image, no explanation.
Final polish: "still human" — one word that carries the whole doubt;
by 2027 being human is no longer the default, it is the claim under test.
"""

LINE = (
    "In 2027, the CAPTCHA will ask you to prove you're still human "
    "— and for the first time, you'll hesitate."
)


def the_line() -> str:
    """Return the entry's one line."""
    return LINE


def main() -> None:
    print(the_line())


if __name__ == "__main__":
    main()
