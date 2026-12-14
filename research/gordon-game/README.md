# Isbell’s conjecture for Gordon’s game

Credit: **sparklesviii**

## Status

Open. This snapshot records results with a stated scope and work that remains. It does not claim a full proof or disproof. [Research issue #69](https://github.com/sparklesviii23/solved-conjectures/issues/69).

## Original question

Determine whether the second player wins Gordon’s game for each prime p > 5. [Niu, Conjecture 1](https://arxiv.org/abs/2612.15582).

Results for prescribed positions, finite primes, or restricted opponents do not settle the conjecture.

## Results in this snapshot

- **Check finite positions and rule out fixed replies.** Exact finite replays check terminal structure through the stated small primes. Separate proofs rule out fixed reply tables and bounded reply menus. These are restrictions on strategy types, not proofs of the conjectured second-player win.
- **Control partial play.** The target-visiting and duration arguments give ways to steer parts of the game against unrestricted opposition. Other results reduce the exits of a designated target from a prescribed mixing position, or identify necessary changes after translations and scalings. They do not establish a forced terminal position from the start.
- **Build winning endgame positions.** Black can force a win after explicit legal prescribed prefixes of length about 40% of the board. The prefix is not forced against arbitrary White play. Other checks classify or certify individual late positions and show that an exact interval can be disrupted from the opening.
- **Win from the start in stated opponent models.** For all sufficiently large primes, either player can win with exponentially high probability against uniform legal proposals even with a small fraction of adaptive overrides. Other proofs extend this to specified bounded-bias or multiple-proposal opponents. Since these results apply to either seat under restricted opposition, they do not prove that Black beats optimal White.

## Files

- [Progress log](UPDATES.md). Read this file for the order and scope of the main results.
- [Evidence and replay index](REPLAY.md). Read this file to find the proof notes, exact checks and tests.

A prescribed legal prefix, a finite game computation, and a restricted-opponent strategy give different types of information. No new Lean formalization is claimed for this snapshot. No priority claim is made. The checks are not external peer review.

[Verification](verification.md) records the release checks.

## Work that remains

Find a way to force a winning terminal position from the actual opening against unrestricted play.
