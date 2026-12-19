Sharp bounds for Uğurlu’s component-count question on vertex deletion
Haobo Ma and Wenlin Zhang (2026). CC BY 4.0.

Run tectonic note.tex with Tectonic 0.17.0 in this directory to obtain
note.pdf. All references and formulas are in note.tex.

Theorem 1 has a written proof. The linked Lean declaration covers the
inclusive tree limits, incoming lower bound, outgoing subcubic infima
and degree-two conclusions. Section 2 gives a written equality example.
The survivor convention is treated in the written argument.
Corollaries 2 to 4 have written proofs.

For an optional check, run python3 check.py (Python 3.10 or later).
It enumerates all attacks for three trees (b,k,q) = (2,1,12), (2,3,20),
(3,1,18) and three graphs from Section 2 with (b,Delta,L) = (2,3,9),
(2,4,11), (3,3,5). Each row gives order, budget, number of attacks,
inclusive maxima and optimizer counts in NC, PC, LCC order. The last
line counts path and cycle cases admitting the balanced profile for
3 <= n <= 12 and 2 <= b < n. All calculations use integers.
