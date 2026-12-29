# First Lee–Yang zeros of Ising covers

**29 December 2026 · Research package · Preliminary, pending independent review**

Start with [K34.md](K34.md). It gives a computer-assisted proof for **every three-sheeted cover of the complete bipartite graph with parts of sizes three and four**, with twelve independent positive couplings and any nonzero nonnegative field direction. All 112 connected representatives, all four degree-three roots and all three lifts per root are included. The calculations certify an inequality of polynomials on a continuous domain.

[Deletion.md](Deletion.md) gives a complementary analytic theorem valid for arbitrary cover degrees subject to a condition on the restriction after one vertex is deleted. Its 63 successful classes and 49 classes outside the test refer solely to that method. The main certificate covers all 112. The label `open` in the deletion table means that the deletion criterion alone did not apply.

## Verification

* Run `python audit.py` to check the supplied records and `python reproduce.py --cc clang` to rebuild the shorter complete calculation. Add `--full --spin` to rebuild the longer calculation and perform an independent exact numerical check at unequal rational inputs. See Section 6 of the main note.
* [audit.log](audit.log) contains the direct scan totals. [spin_check.log](spin_check.log) records the independent spin sums. The two expansion programs can be read in [flow.c](flow.c) and [sector.c](sector.c).
* For the deletion theorem run `python orbits.py`, `python split_test.py`, `python classify.py` and `python boundary.py`. Run from this directory with assertions enabled.
* Three Lean files check individual lemmas. The logs and replay messages are included. The complete Ising argument and the enumeration are not formalized in Lean.

All files in the archive except the checksum manifest itself have SHA-256 digests in SHA256SUMS. No executables are required from the author.

