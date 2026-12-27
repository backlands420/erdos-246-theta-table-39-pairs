# Erdős #246 — exact completeness thresholds θ(a,b), extended table (computational partial result)

For coprime 2 < a < b, θ(a,b) is the largest positive integer that is not a sum of distinct elements of {a^k b^l : k,l >= 0}. Completeness of the set (every large integer is representable) is a theorem (Birch 1959; Cassels). This repository does not reprove that; it gives exact finite values.

## Result
`data/results.csv`: exact θ(a,b) and the number of non-representable positive integers for 39 coprime pairs with 3 <= a <= 10, a < b <= 16. These contain the 18 pairs of an earlier reader submission (David Balsa, 26 Dec 2026; all 18 values and counts reproduced) and add 21 new pairs, e.g. θ(3,13)=1593, θ(4,15)=186858, θ(6,13)=2726964, θ(7,8)=13488084, θ(7,16)=10453932, θ(10,13)=15159735.
Pairs where the method did not finish within the memory cap (bitset to 10^9): (7,13), (7,15), (8,9), (8,15), (9,10), (9,16), (10,11).

## Method (src/solve246.py)
1. Guess θ = largest non-member below M/4 of the subset-sum set of all elements <= M (bitset DP, big integers), M = 4*10^6 and grown x4 if needed.
2. Certificate for each guess, in exact integer arithmetic: with s_1<s_2<... the elements and P_n their partial sums, L = θ+1: (1) for some n0, s_{n0} >= θ, θ is not a subset sum of s_1..s_{n0}, and its subset sums contain all of [L, P_{n0}-L]; (2) s_{n+1} <= P_n - 2L + 1 for every n >= n0 up to the analytic cutoff max(a^{2ab}, (2L-1)/a); (3) beyond the cutoff the step inequality holds automatically (a*s_n is an element, and P_n > s_n log_a(s_n)/b). By induction the subset sums contain [L, P_n-L] for all n >= n0, so every integer >= L is representable; θ itself is not. The certificate is the one used in the earlier submission; the code here is our own.

## Verification (src/verify246_independent.py)
Different implementation (numpy boolean DP, no certificate, window 8*θ, at most 1.2*10^8): max non-representable value equals θ and the count is reported, for all 39 pairs (`data/verify.log`: 39 OK, 0 mismatch). The infinite tail rests on the certificate above, which was run, not independently re-derived by a second program. No Lean, no human referee.

## Second check before publishing
A second Claude session re-derived the certificate (the induction step, and the tail: beyond max(a^{2ab}, (2L-1)/a) one has s_{n+1} <= a·s_n and P_n > s_n·log_a(s_n)/b >= a·s_n + 2L - 1, using for each k the largest a^k b^l <= s_n, which exceeds s_n/b). It then wrote its own implementation, review/check2_246.py (run as `python check2_246.py data/results.csv a,b ...`). That script builds its own element list and bitset, checks that θ is not a subset sum and counts the non-representable integers below θ+1, and runs the full certificate (prefix cover plus every step inequality up to the cutoff). It reproduces θ, the count, n0 and the number of step checks for 30 of the 39 pairs: every pair with θ < 9·10^5. For the 9 larger pairs ((6,13), (7,8), (7,12), (7,16), (8,13), (9,11), (9,13), (9,14), (10,13)) only the numpy window check and the main program cover them. David Balsa's submission on this site (eju5g9, 18 pairs) is the previous table.
