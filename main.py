#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Prints a single line: a dog's Yelp-style review of the human it lives
with -- a star rating, one complaint, and the reason it keeps coming back.
Deterministic, standard library only.
"""

REVIEW = (
    "\u2605\u2605\u2605\u2606\u2606 Three stars: he 'taste-tests' my biscuits, "
    "hogs the sunny spot by the window, but the 6 a.m. belly rubs and the "
    "stolen-sock pile by his shoes keep me renewing my lease."
)


def main() -> None:
    print(REVIEW)


if __name__ == "__main__":
    main()
