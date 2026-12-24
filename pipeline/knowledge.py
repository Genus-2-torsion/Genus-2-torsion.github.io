"""Curated, cited facts used by the census: the bibliography, class-specific impossibility
results, and for each torsion group and each side of the census (geometrically simple /
geometrically split) what is known about *infinitely many* realisations.

Nothing here is asserted from memory.  Every entry cites a source in SOURCES, and the sources that
are tables or records are copied verbatim into data/knowledge/sources/ (see PROVENANCE.md there).

Grades of the "infinitely many?" answer:

  exact   -- certified: infinitely many pairwise non-isomorphic curves whose Jacobian is in the
             class and has J(Q)_tors isomorphic to G *exactly*.  On the simple side this is the
             L1-L3 standard of the lab record (a marked family with an exact fiber, one
             geometrically simple fiber, pairwise distinct G2-invariants), over a rational base or
             over a curve with infinitely many rational points (a rank-1 elliptic curve).  The
             certificates are in that record; since 2026-10-18 every simple-side 'exact' grade also has
             an explicit residue-class certificate in data/knowledge/sources/family_*_certificate.log
             (or trivial_torsion_family.log), on which every member of a residue class is exact.
  family  -- a positive-dimensional family of curves with J(Q)_tors *containing* G is proven in
             the cited source (infinitely many members in moduli); exactness of the torsion, or
             the class, for infinitely many members is not certified.  A group inherits this grade
             from any recorded group containing it (is_subgroup).
  open    -- no positive-dimensional construction is recorded.
  finite  -- proved: only finitely many curves, up to Q-isomorphism, on this side of the census have the
             group, and every one of them is in the census.  The record lists them ("curves", "count");
             the label shows their number.  The build refuses any other curve with the group on that side.
  impossible -- no Jacobian in this side of the census can have the group, by a cited proof.
"""

from __future__ import annotations

# --------------------------------------------------------------------------- bibliography

SOURCES = {
    "BNSS2026": {
        "short": "Balakrishnan–Najman–Shnidman–Sutherland 2026", "year": 2026,
        "cite": "J. S. Balakrishnan, F. Najman, A. Shnidman, A. V. Sutherland, Rational torsion on simple genus two Jacobians, arXiv:2608.28543 (2026).",
        "url": "https://arxiv.org/abs/2608.28543",
        "used_for": "Tables 1 and 2 (the seed curves and their sources); Theorem 3.3 ([2,2,2,12] family), Corollary 4.3 and 4.6 ([2,2,4,4]), Theorem 4.7 ([2,2,2,8]); the uniqueness of the [2,2,20] curve in its family; the mechanism (F₁ − F₂ constant) of the [2,2,12] family",
    },
    "Genus2Torsion": {
        "short": "Genus2Torsion repository", "year": 2026,
        "cite": "J. S. Balakrishnan, F. Najman, A. Shnidman, A. V. Sutherland, Genus2Torsion GitHub repository (verification scripts and machine-readable tables), https://github.com/AndrewVSutherland/Genus2Torsion, 2026.",
        "url": "https://github.com/AndrewVSutherland/Genus2Torsion",
        "used_for": "table1.txt, table2.txt (copied to data/knowledge/sources/), the geometric-simplicity criterion and the explicit covers used as splitness certificates",
    },
    "Genus2TorsionNotebook": {
        "short": "Genus2TorsionNotebook repository", "year": 2026,
        "cite": "J. S. Balakrishnan, F. Najman, A. Shnidman, A. V. Sutherland, Genus2TorsionNotebook GitHub repository (the project's lab notebook), https://github.com/AndrewVSutherland/Genus2TorsionNotebook, 2026.",
        "url": "https://github.com/AndrewVSutherland/Genus2TorsionNotebook",
        "used_for": "the member formula of Nicholls' family Λ₃₃₄ (notes/claude_ov_88_2026_07_25.md, code/claude_ov_88verify.m) used for the [2,4,4] certificate, and the conjugation self-gluing of the X₁(8) curve (notes/claude_split_2266_1212_session_2026_08_13.md, §2.1) used for the split [8,8] certificate",
    },
    "Najman2026": {
        "short": "Najman 2026 (unpublished)", "year": 2026,
        "cite": "F. Najman, Which torsion groups are realized by infinitely many simple Jacobians? The record (torsion_jac/notes/census_infinity_record.md, 2026-08-21, unpublished; Magma scripts and logs in the private repository F-Najman/torsion_jac). Copied to data/knowledge/sources/census_infinity_record.md.",
        "url": "data/knowledge/sources/census_infinity_record.md",
        "used_for": "the families behind most 'exact' grades of the ∞ column on the simple side (each also certified here by a residue-class certificate, 2026-10-18), and the notes on the open ones",
    },
    "Audit2026": {
        "short": "audit of 2026-09-18", "year": 2026,
        "cite": "Audit of https://genus-2-torsion.github.io/ (18 September 2026): report and Magma scripts in notes/audit_2026-09-18/. Its findings were re-verified here (see the notes).",
        "url": "notes/audit_2026-09-18/report.md",
        "used_for": "the corrected conductors of nine split curves, the corrected [2] family, the exact-infinitude argument for [2,2,2,12], the split [2,2,2,2] example, the DOI corrections",
    },
    "ThisSite": {
        "short": "this site (Magma log)", "year": 2026,
        "cite": "Computation for this census on the Mordell workstation (Magma V2.29-4; the logs of 2026-10-16 and later, V2.30-1); script and log in the repository.",
        "url": "data/knowledge/sources/",
        "used_for": "family certificates computed for this census: trivial_torsion_family.log, family_2_certificate.log, family_22212_certificate.log, family_312_certificate.log, family_19_certificate.log, and the residue-class certificates family_13, _15, _16, _17, _24, _25, _26, _214, _216, _228, _2214_certificate.log of 2026-10-13 (scripts in pipeline/magma/, shared argument in family_cert_lib.m); family_244_certificate.log (simple [2,4,4]), family_88_split_certificate.log (split [8,8]), family_22216_split_certificate.log (split [2,2,2,16]), and family_14, _210, _214, _2210, _2226_split_certificate.log of 2026-10-18 (split [14], [2,10], [2,14], [2,2,10], [2,2,2,6]); and of 2026-10-18 the residue-class certificates of the trivial group and of the record's 36 simple families (family_1, _3, _4, _5, _6, _7, _8, _9, _10, _11, _12, _14, _18, _20, _21, _22, _23, _30, _32, _33, _44, _210, _220, _224, _2210, _2222, _2224, _2226, _2228, _2244, _22210, _2_2, _2_2_2, _2_4, _2_6, _2_8, _2_12_certificate.log) and family_412_split_certificate.log (split [4,12]); and of 2026-10-18 (later) family_3_6, _2_2_6, _2_2_12, _2_2_12_control_certificate.log (simple [3,6], [2,2,6], [2,2,12]) and family_18_split, family_218_split_certificate.log (split [18], [2,18]); and of 2026-10-19 the split certificates family_1_split, family_2_split, family_3_split, family_2_2_split, family_4_split, family_5_split, family_6_split, family_7_split, family_2_2_2_split, family_2_4_split, family_8_split, family_3_3_split, family_9_split, family_10_split, family_2_6_split, family_12_split, family_15_split, family_2_2_2_2_split, family_2_2_4_split, family_2_8_split, family_4_4_split, family_16_split, family_3_6_split, family_20_split, family_21_split, family_2_2_6_split, family_2_12_split, family_24_split, family_5_5_split, family_3_9_split, family_27_split, family_30_split, family_2_2_2_4_split, family_2_2_8_split, family_2_4_4_split, family_2_16_split, family_4_8_split, family_35_split, family_3_12_split, family_6_6_split, family_36_split, family_40_split, family_45_split, family_2_2_12_split, family_2_24_split, family_5_10_split, family_2_30_split, family_60_split, family_2_2_2_8_split, family_2_2_4_4_split, family_2_2_16_split, family_2_4_8_split, family_2_6_6_split, family_3_24_split, family_6_12_split, family_2_2_24_split, family_2_48_split, family_2_2_4_8_split_certificate.log (the split-side sweep: (3,3)-gluings with a fixed elliptic curve, isogenous-pair and Howe–Leprévost–Poonen (2,2)-gluings); and family_48_split_certificate.log (split [48], Howe's family over a rank-2 elliptic curve); and family_3_9_certificate.log (simple [3,9], 2026-10-19); and family_4_8_certificate.log, family_2_4_8_certificate.log (simple [4,8] and [2,4,8], 2026-10-19); and family_28_certificate.log (simple [28], the family of Platonov–Fedorov 2018, 2026-10-19); and split_11_remark.log (why the construction of the split [11] curve 11.b gives only finitely many curves, 2026-10-20); and leprevost_3_9_split.log (every member of Leprévost's [3,9] family is geometrically split, 2026-10-20)",
    },
    "Simple2182026": {
        "short": "simple [2,18] infinitude proof (2026)", "year": 2026,
        "kind": "proof",
        "cite": "Infinitely many geometrically simple genus-two Jacobians with rational torsion Z/2Z × Z/18Z, census proof of 16 November 2026. An explicit rational relation-lattice family, exact torsion and geometric simplicity on k ≡ 0 (mod 85), and infinitely many geometric isomorphism classes.",
        "url": "proofs/simple-2-18.html",
        "used_for": "exact infinitude of simple [2,18]; downloadable PDF/LaTeX, pipeline/magma/family_2_18_simple_certificate.m and its log, and independent Sage checks in data/knowledge/sources/family_2_18_independent_check.py/.log",
    },
    "Gsplit442026": {
        "short": "[4,4] infinitude for Jacobians simple over ℚ and geometrically split", "year": 2026,
        "kind": "proof",
        "cite": "Infinitely many genus 2 Jacobians simple over ℚ with geometric splitting and exact torsion [4,4]. Census proof with a conic parametrization and Magma verification.",
        "url": "proofs/gsplit-4-4.html",
        "used_for": "Infinitely many geometric isomorphism classes with exact torsion [4,4] in the class simple over ℚ and split over ℚ̄.",
    },
    "Split4162026": {
        "short": "split [4,16] infinitude proof (2026)", "year": 2026,
        "kind": "proof",
        "cite": "Infinitely many split genus-2 Jacobians with rational torsion Z/4Z × Z/16Z, census proof of 20 October 2026. Explicit rational family, exact torsion for every rational parameter, and infinitely many geometric isomorphism classes; standalone Magma certificate and successful log.",
        "url": "proofs/split-4-16.html",
        "used_for": "exact infinitude of split [4,16]; the proof, downloadable LaTeX, pipeline/magma/family_416_split_certificate.m, and data/knowledge/sources/family_416_split_certificate.log",
    },
    "QSplitPrimeObstruction": {
        "short": "prime torsion obstruction for splitting over ℚ", "year": 2026,
        "kind": "proof",
        "cite": "Prime torsion on abelian surfaces split over Q: a consequence of Mazur's theorem, census proof of 20 October 2026.",
        "url": "proofs/qsplit-prime-obstruction.html",
        "used_for": "impossibility in the split-over-ℚ class for every group whose order has a prime divisor greater than 7; applies to 14 current census groups",
    },
    "QSplitTwoRankObstruction": {
        "short": "2-rank obstruction for splitting over ℚ", "year": 2026,
        "kind": "proof",
        "cite": "The 2-rank of abelian surfaces split over Q: a consequence of Mazur's theorem, census proof of 21 October 2026.",
        "url": "proofs/qsplit-two-rank-obstruction.html",
        "used_for": "impossibility of [2,2,14] and [2,2,2,10] in the split-over-ℚ class: a rational point of order 7 forces 2-rank at most 2, and 2-rank 4 excludes points of order 5 and 7",
    },
    "QSplitOrder256Obstruction": {
        "short": "order-256 obstruction for splitting over ℚ", "year": 2026,
        "kind": "proof",
        "cite": "Six exclusions at rational torsion order 256, census proof of 11 November 2026. A principally polarized abelian surface split over Q with rational torsion of order 256 has full rational 2-torsion, at every splitting degree.",
        "url": "proofs/qsplit-order-256-obstruction.html",
        "used_for": "excludes the exact groups [4,64], [8,32], [16,16], [2,2,64], [2,4,32], and [2,8,16] in the split-over-ℚ class, including groups not represented in the census; complete PDF/LaTeX and supplementary exact matrix checks",
    },
    "GeometricSevenExclusions": {
        "short": "seven exclusions at orders 80, 160 and 192 (2026)", "year": 2026,
        "kind": "proof",
        "cite": "Seven exclusions for exact rational torsion on geometrically split genus-two Jacobians, census proof of 18 November 2026.",
        "url": "proofs/geometric-80-160-192-obstruction.html",
        "used_for": "The exact groups [4,20], [2,80], [4,40], [2,96], [4,48], [8,24] and [2,2,48] are impossible for geometrically split Jacobians.",
    },
    "Geometric315Obstruction": {
        "short": "geometric splitting and rational [3,15] (2026)", "year": 2026,
        "kind": "proof",
        "cite": "Prime divisors of rational torsion on geometrically split abelian surfaces with rational (ℤ/3)², census proof of 18 November 2026.",
        "url": "proofs/geometric-3-15-obstruction.html",
        "used_for": "Two independent rational points of order 3 on a geometrically split genus-2 Jacobian preclude rational torsion of prime order at least 5.",
    },
    "QSimple432Obstruction": {
        "short": "Exclusion of exact [4,32] (2026)", "year": 2026,
        "kind": "proof",
        "cite": "An exclusion for the exact torsion group [4,32], census proof of 14 December 2026.",
        "url": "proofs/qsimple-432-obstruction.html",
        "used_for": "Theorem 1 shows that for a principally polarized surface simple over ℚ and split over ℚ̄, a rational subgroup [4,32] forces full rational torsion [2,4,32]. Whether [2,4,32] occurs in this class remains open.",
    },
    "Geometric98Obstruction": {
        "short": "Exclusion of order 98 (2026)", "year": 2026,
        "kind": "proof",
        "cite": "An exclusion of order 98 for geometrically split genus-two Jacobians, census proof of 14 December 2026.",
        "url": "proofs/geometric-98-obstruction.html",
        "used_for": "Theorem 1 excludes rational points of order 98 on geometrically split Jacobians. Corollary 2 gives the remaining possibilities when 49 divides the rational torsion order, or when the Jacobian is simple over ℚ and has a rational 7-point.",
    },
    "QSimpleCuboid": {
        "short": "Two torsion groups and the perfect cuboid problem (2026)", "year": 2026,
        "kind": "proof",
        "cite": "Two torsion groups and the perfect cuboid problem, census proof of 14 December 2026.",
        "url": "proofs/qsimple-cuboid.html",
        "used_for": "Criteria for [2,2,4,4] and [2,2,4,8] for Jacobians simple over ℚ and split over ℚ̄. Existence in this class remains open for both groups.",
    },
    "QSimple88Obstruction": {
        "short": "[8,8] and [2,2,4,16] force splitting over ℚ (2026)", "year": 2026,
        "kind": "proof",
        "cite": "Two independent rational points of order eight on a geometrically split abelian surface, census proof of 14 December 2026.",
        "url": "proofs/qsimple-88-obstruction.html",
        "used_for": "Theorem 1 excludes subgroups [8,8] and [2,2,4,16] for principally polarized surfaces simple over ℚ and split over ℚ̄. Corollary 2 leaves [2,4,32] and [2,2,2,32] as the only possible 2-primary groups of order 256 in this class.",
    },
    "GeometricPrimary3": {
        "short": "rational 27-torsion and the [54] exclusion (2026)", "year": 2026,
        "kind": "proof",
        "cite": "Rational 27-torsion on geometrically split abelian surfaces, census proof of 14 December 2026. The rational 3-primary torsion has order at most 81. On a principally polarized surface simple over ℚ and split over ℚ̄, a rational point of order 27 forces the full torsion group to be [27] or [81].",
        "url": "proofs/geometric-primary-3.html",
        "used_for": "Theorem 1 excludes [54] for Jacobians simple over ℚ and split over ℚ̄. Theorem 5 and Corollary 6 give a gluing criterion and a bounded search for the open case split over ℚ. Corollary 7 restricts both split classes.",
    },
    "NajmanSextic2026": {
        "short": "Najman, sextic torsion (2026)", "year": 2026,
        "cite": "F. Najman, Classification of torsion of elliptic curves over sextic fields, arXiv:2611.03933 (2026).",
        "url": "https://arxiv.org/abs/2611.03933",
        "used_for": "Theorem 1.1 gives [27] and [3,9] as the only sextic elliptic torsion groups of order divisible by 27.",
    },
    "GeometricLargePrimeSplitting": {
        "short": "8ℓ-torsion splitting proof (2026)", "year": 2026,
        "kind": "proof",
        "cite": "Large prime divisors and the 2-primary part of rational torsion on geometrically split abelian surfaces, census proof of 12 December 2026. If 8ℓ divides the rational torsion order of a principally polarized abelian surface over Q (polarization over Q) that is geometrically split, for a prime ℓ ≥ 7, then the surface is split over Q, ℓ = 7 and its rational torsion is [56], [2,28] or [2,56]. For a non-CM geometric square, a determinant congruence on T_2A and a character on A[ℓ] show that the endomorphisms are defined over a field of degree at most two; the torsion of elliptic curves over quadratic fields then excludes surfaces simple over Q, and a point count at 3 excludes CM squares. For surfaces split over Q the list follows from Mazur's theorem. The proof uses no computer calculation.",
        "url": "proofs/geometric-8l-splitting.html",
        "used_for": "impossibility in the split-over-ℚ class of every group with 7-torsion and 2-primary order at least eight other than [56], [2,28] and [2,56], such as [112], [4,28], [2,84] and [7,56] (none has a census row); a second, computer-free proof that [2,2,14], [2,28] and every group with 7-torsion and 2-primary order at least eight are impossible in the geometrically split, simple-over-ℚ class",
    },
    "Geometric256Obstruction": {
        "short": "geometric [16,16], [8,32], [2,8,16], [2,2,4,12] exclusion proof (2026)", "year": 2026,
        "kind": "proof",
        "cite": "Rational 8-torsion pairs on geometrically split abelian surfaces, census proof of 12 December 2026. A principally polarized abelian surface over Q (polarization over Q) that is geometrically split has no rational torsion subgroup containing [16,16], [8,32], [2,8,16] or [2,2,4,12]. For surfaces simple over Q, two independent rational points of order 8 force a trace congruence on T_2A, the endomorphism field is then Q(i), the non-CM square is excluded by Tate curves at 3, and the two conjugate elliptic factors over Q(i) (torsion classification over Q(i)) leave no room for the three groups of order 256; [2,2,4,12] follows from the 3-torsion bound in that class. For surfaces split over Q, the order-256 groups are the census order-256 theorem and [2,2,4,12] follows from Mazur's theorem, which forces a rational point of order 8.",
        "url": "proofs/geometric-order-256-obstruction.html",
        "used_for": "impossibility of [16,16], [8,32] and [2,8,16] in the geometrically split, simple-over-ℚ class (the split-over-ℚ class is the order-256 theorem), and of [2,2,4,12] in the split-over-ℚ class (the ℚ-simple class is the 3-torsion bound); none of these groups has a census row",
    },
    "GeometricExponent64Obstruction": {
        "short": "geometric exponent-64 and [2,2,64], [4,64], [128] exclusion proof (2026)", "year": 2026,
        "kind": "proof",
        "cite": "Two more exclusions for geometrically split abelian surfaces, census proof of 12 December 2026. A principally polarized abelian surface over Q (polarization over Q) that is geometrically split has rational 2-primary torsion of exponent at most 64, and if it has a rational point of order 64 its full rational torsion group is [64] or [2,64]; in particular [2,2,64], [4,64] and [128] are impossible. For surfaces simple over Q the elliptic factors are conjugate over a quadratic field and no curve in their isogeny classes has a point of order 16 (Bruin-Najman); [2,2,64] then follows from a determinant relation for the gluing, and [4,64] from a 2-descent showing that the -1 twist of X_1(16) has Mordell-Weil group J[2](Q), with a Python and an independent Magma certificate.",
        "url": "proofs/geometric-exponent-64-obstruction.html",
        "used_for": "impossibility of [2,2,64] and [4,64] in the geometrically split, simple-over-ℚ class (the split-over-ℚ class is the order-256 theorem), and of [128] and of every group with a point of order 64 other than [64] and [2,64] in both geometrically split classes; none of these groups has a census row",
    },
    "QSplitConditions": {
        "short": "necessary conditions for the open split-over-ℚ groups (2026)", "year": 2026,
        "kind": "proof",
        "cite": "Necessary conditions for genus-2 Jacobians split over Q with torsion [25], [32], [2,28], [2,2,20] or [2,2,2,12], census proof of 15 November 2026. The complementary elliptic curves have prescribed torsion and gluing degree; an abelian surface isogenous over Q to the square of an elliptic curve has no rational point of order 25 or 32; local comparisons of the elliptic Galois representations force multiplicative reduction at 2, 3, 5, 7, 11 and 13 for [2,2,2,12] and split multiplicative reduction at 3 and 5 for [2,28]; for [25] a Kummer argument at 5 and a uniform trace relation modulo 25 force semistability and give the 66/210 dichotomy, and a comparison over Cremona's tables below conductor 500,000 gives the conductor bound; Magma checks in qsplit_conditions_checks.log.",
        "url": "proofs/qsplit-necessary-conditions.html",
        "used_for": "the notes on the split side of [25], [32], [2,28], [2,2,20] and [2,2,2,12], which have neither an example nor an exclusion in the split-over-ℚ class; necessary conditions only, not exclusions",
    },
    "Olson1974": {
        "short": "Olson 1974", "year": 1974,
        "cite": "L. D. Olson, Points of finite order on elliptic curves with complex multiplication, Manuscripta Math. 14 (1974), 195–205.",
        "url": "https://doi.org/10.1007/BF01171442",
        "used_for": "a CM elliptic curve over ℚ has no rational point of order 8",
    },
    "RouseZureickBrown2015": {
        "short": "Rouse–Zureick-Brown 2015", "year": 2015,
        "cite": "J. Rouse and D. Zureick-Brown, Elliptic curves over Q and 2-adic images of Galois, Research in Number Theory 1 (2015), article 12.",
        "url": "https://arxiv.org/abs/1402.5997",
        "used_for": "Corollary 1.3: the index of a non-CM elliptic 2-adic image divides 64 or 96; rational torsion [2,8] therefore forces the full pointwise stabilizer of that torsion",
    },
    "BruinDoerksen2011": {
        "short": "Bruin–Doerksen 2011", "year": 2011,
        "cite": "N. Bruin and K. Doerksen, The arithmetic of genus two curves with (4,4)-split Jacobians, Canad. J. Math. 63 (2011).",
        "url": "https://arxiv.org/abs/0902.3480",
        "used_for": "Section 2, especially Proposition 2.8 and Lemma 2.6: complementary elliptic curves and gluing along an anti-isometry in a principally polarized abelian surface",
    },
    "BruinNajman2017": {
        "short": "Bruin–Najman 2017", "year": 2017,
        "cite": "P. Bruin, F. Najman, Fields of definition of elliptic curves with prescribed torsion, Acta Arith. 181 (2017), 85–95 (arXiv:1607.05394).",
        "url": "https://arxiv.org/abs/1607.05394",
        "used_for": "Theorem 1.1: every elliptic curve over a quadratic field with a point of order 16 is a base change of an elliptic curve over Q; used in the geometric exponent-64 exclusion",
    },
    "Mazur1977": {
        "short": "Mazur 1977", "year": 1977,
        "cite": "B. Mazur, Modular curves and the Eisenstein ideal, Publ. Math. IHÉS 47 (1977), 33–186.",
        "url": "https://www.numdam.org/item/PMIHES_1977__47__33_0/",
        "used_for": "Theorem (8): rational torsion on elliptic curves; the prime torsion and 2-rank obstructions for abelian surfaces split over ℚ",
    },
    "Geometric2329Obstruction": {
        "short": "geometric [23] and [29] exclusion proof (2026)", "year": 2026,
        "kind": "proof",
        "cite": "Geometrically split abelian surfaces cannot have rational 23- or 29-torsion, census proof of 20 October 2026. Elliptic torsion bounds, the endomorphism field, and a residual representation argument.",
        "url": "proofs/geometric-23-29-obstruction.html",
        "used_for": "impossibility of [23] and [29] for every geometrically split abelian surface over ℚ, independently of the geometric splitting degree",
    },
    "Geometric31Obstruction": {
        "short": "geometric [31] exclusion proof (2026)", "year": 2026,
        "kind": "proof",
        "cite": "No rational 31-torsion on a geometrically split abelian surface, census proof of 20 October 2026. Elliptic torsion bounds and a Galois-stable split quadratic order in the geometric endomorphism algebra.",
        "url": "proofs/geometric-31-obstruction.html",
        "used_for": "impossibility of [31] for every geometrically split abelian surface over ℚ, independently of the geometric splitting degree",
    },
    "Geometric3334Obstruction": {
        "short": "geometric [33] and [34] exclusion proof (2026)", "year": 2026,
        "kind": "proof",
        "cite": "No rational points of order 33 or 34 on geometrically split abelian surfaces, census proof of 20 October 2026. Combining coprime torsion within an elliptic isogeny class, quartic elliptic torsion, and the Galois action on geometric endomorphisms.",
        "url": "proofs/geometric-33-34-obstruction.html",
        "used_for": "impossibility of [33] and [34] for every geometrically split abelian surface over ℚ, independently of the geometric splitting degree",
    },
    "Geometric17Obstruction": {
        "short": "geometric [17] exclusion proof (2026)", "year": 2026,
        "kind": "proof",
        "cite": "No rational 17-torsion on geometrically split abelian surfaces, census proof of 10 November 2026. Elliptic torsion over fields of degree at most 2, a point count at 2 for CM squares, residual representations at 17, and, for a cyclic quartic endomorphism field, a point of X₀(34) over a real quadratic field that w₂ maps to its conjugate; Magma checks in geometric_17_checks.log.",
        "url": "proofs/geometric-17-obstruction.html",
        "used_for": "impossibility of [17] (and of every group with a point of order 17) for every geometrically split abelian surface over ℚ, independently of the geometric splitting degree and of the polarization",
    },
    "QSimple2214Obstruction": {
        "short": "ℚ-simple geometric [2,2,14] exclusion proof (2026)", "year": 2026,
        "kind": "proof",
        "cite": "Rational 7-torsion and the 2-rank of geometrically split abelian surfaces, census proof of 10 November 2026. On a geometrically split abelian surface over Q that is simple over Q, a rational point of order 7 forces rational 2-torsion of rank at most 2: Kenku–Momose over the quadratic field of definition of the elliptic curves, a point count at 3 for CM squares, and a determinant argument modulo 2 for cyclic cubic and sextic endomorphism fields.",
        "url": "proofs/qsimple-2214-obstruction.html",
        "used_for": "impossibility of [2,2,14] in the geometrically split, simple-over-ℚ class; with QSplitTwoRankObstruction, on the whole geometrically split side",
    },
    "QSimple228Obstruction": {
        "short": "ℚ-simple geometric [2,28] exclusion proof (2026)", "year": 2026,
        "kind": "proof",
        "cite": "Rational 7-torsion and the 2-primary torsion of geometrically split principally polarized abelian surfaces, census proof of 11 November 2026. If the surface is simple over Q and has a rational point of order 7, its rational 2-primary torsion has order at most four. A 3-adic polarization obstruction handles cyclic cubic endomorphism fields; a discriminant cover of X_0(21) and Frobenius at 29 handle cyclic sextic fields.",
        "url": "proofs/qsimple-228-obstruction.html",
        "used_for": "impossibility of [2,28] only in the geometrically split, simple-over-ℚ class, at every geometric splitting degree; also excludes any group with 7-torsion and 2-primary order at least eight in that class, including groups outside the census; requires a principal polarization",
    },
    "QSimple35Obstruction": {
        "short": "ℚ-simple geometric [35] and [70] exclusion proof (2026)", "year": 2026,
        "kind": "proof",
        "cite": "No rational 35-torsion on a geometrically split abelian surface simple over Q, census proof of 20 October 2026. Coprime torsion in elliptic isogeny classes and a cyclotomic obstruction from the polarization.",
        "url": "proofs/qsimple-35-obstruction.html",
        "used_for": "impossibility of [35] and [70] only in the geometrically split, simple-over-ℚ class",
    },
    "Geometric22Obstruction": {
        "short": "geometric [22] exclusion proof (2026)", "year": 2026,
        "kind": "proof",
        "cite": "No rational points of order 22 on geometrically split abelian surfaces, census proof of 21 October 2026. A residual tensor argument at 11 for non-CM geometric squares, torsion of quadratic Q-curves and of CM elliptic curves, and coprime torsion in an elliptic isogeny class over a quadratic field.",
        "url": "proofs/geometric-22-obstruction.html",
        "used_for": "impossibility of [22] and [2,22] for every geometrically split abelian surface over ℚ, independently of the geometric splitting degree",
    },
    "Geometric11MixedObstruction": {
        "short": "rational 11-torsion on geometrically split surfaces (2026)", "year": 2026,
        "kind": "proof",
        "cite": "Rational 11-torsion on geometrically split abelian surfaces, census proof of 19 November 2026.",
        "url": "proofs/geometric-11-mixed-obstruction.html",
        "used_for": "a geometrically split abelian surface over ℚ with rational 11-torsion has exact torsion [11] or [121], excluding [55] and [77] at every splitting degree",
    },
    "Geometric19Unique": {
        "short": "uniqueness of X₁(13) for rational 19-torsion (2026)", "year": 2026,
        "kind": "proof",
        "cite": "The unique geometrically split genus-two Jacobian over Q with a rational point of order 19, census proof of 27 November 2026. A geometrically split abelian surface over Q with a rational point of order 19 is Q-isogenous to J_1(13), and a genus-2 curve over Q whose Jacobian is such a surface is Q-isomorphic to X_1(13). Local point counts at 2 and 3 exclude CM squares; for non-CM squares a real quadratic point on X_0(57), Box's determination of the quadratic points on X_0(57), the residual 19-adic representation and an automorphism of order three determine the isogeny class and the curve; Magma checks in qsimple_19_unique_checks.log.",
        "url": "proofs/geometric-19-unique.html",
        "used_for": "the note on the geometrically split side of [19]: with Mazur's theorem in the split-over-ℚ class, the side consists of exactly one curve, 19.b = X₁(13)",
    },
    "Geometric2639Obstruction": {
        "short": "geometric [26] and [39] exclusion proof (2026)", "year": 2026,
        "kind": "proof",
        "cite": "No rational points of order 26 or 39 on geometrically split abelian surfaces, census proof of 21 October 2026. Coprime torsion in elliptic isogeny classes over fields of degree at most 4, a local point count at 2 and 3 for CM squares, residual representations at 13 for non-CM squares, and, for a cyclic sextic endomorphism field, the rational points of X_0(39)/w_3 and the 3-torsion; Magma checks in geometric_26_39_x039_w3.log.",
        "url": "proofs/geometric-26-39-obstruction.html",
        "used_for": "impossibility of [26], [2,26] and [39] for every geometrically split abelian surface over ℚ, independently of the geometric splitting degree",
    },
    "QSimple13Obstruction": {
        "short": "ℚ-simple geometric [13] exclusion proof (2026)", "year": 2026,
        "kind": "proof",
        "cite": "No rational 13-torsion on a geometrically split genus-2 Jacobian simple over Q, census proof of 21 October 2026. Case analysis of the Galois action on the geometric endomorphism algebra; in the only two cases that allow a rational point of order 13, the isogeny class carries no principal polarization, or only product polarizations. Standalone Magma scripts and logs.",
        "url": "proofs/qsimple-13-obstruction.html",
        "used_for": "impossibility of [13] in the geometrically split, simple-over-ℚ class; uses the principal polarization of the Jacobian",
    },
    "QSimple30Obstruction": {
        "short": "ℚ-simple geometric [30] exclusion proof (2026)", "year": 2026,
        "kind": "proof",
        "cite": "No rational 30-torsion on a geometrically split abelian surface simple over Q, census proof of 21 October 2026. Coprime torsion in elliptic isogeny classes, a local obstruction at 2 for CM squares (no Q_2-point of order 15, via good reduction over a totally ramified extension and Tate's theorem), and a residual Galois argument at 5 for non-CM squares.",
        "url": "proofs/qsimple-30-obstruction.html",
        "used_for": "impossibility of [30], [60] and [2,30] only in the geometrically split, simple-over-ℚ class",
    },
    "QSimple63Obstruction": {
        "short": "ℚ-simple geometric [63] exclusion proof (2026)", "year": 2026,
        "kind": "proof",
        "cite": "No rational 63-torsion on a geometrically split abelian surface simple over Q, census proof of 21 October 2026. Coprime torsion in elliptic isogeny classes, residual representations at 7, the 3-torsion of non-CM squares with cyclic sextic endomorphism field, and the cubic 21-torsion of 162b1 with a point count at 5; Magma checks in qsimple_63_arithmetic.log.",
        "url": "proofs/qsimple-63-obstruction.html",
        "used_for": "impossibility of [63] only in the geometrically split, simple-over-ℚ class",
    },
    "QSimpleRankTwoObstruction": {
        "short": "ℚ-simple geometric [5,5], [5,10] and [7,7] exclusion proof (2026)", "year": 2026,
        "kind": "proof",
        "cite": "Rational p-torsion of rank two on geometrically split abelian surfaces simple over Q, census proof of 21 October 2026. Polarization duality restricts the residual composition factors to 1, χ and χ⁻¹ for p ≥ 5; the Galois action on the geometric endomorphism algebra and complex conjugation then give a contradiction.",
        "url": "proofs/qsimple-rank-two-obstruction.html",
        "used_for": "impossibility of [5,5], [5,10] and [7,7] only in the geometrically split, simple-over-ℚ class",
    },
    "DNQuartic2025": {
        "short": "Derickx–Najman 2025", "year": 2025,
        "cite": "M. Derickx, F. Najman, Classification of torsion of elliptic curves over quartic fields, arXiv:2412.16016v2 (2025).",
        "url": "https://arxiv.org/abs/2412.16016v2",
        "used_for": "Theorem 1.1: no elliptic curve over a quartic field has a point of order 26, 30, 33, 34, 35, or 39; used in the geometric exclusions",
    },
    "DKSS2023": {
        "short": "Derickx–Kamienny–Stein–Stoll 2023", "year": 2023,
        "cite": "M. Derickx, S. Kamienny, W. Stein, M. Stoll, Torsion points on elliptic curves over number fields of small degree, Algebra Number Theory 17 (2023), 267–308.",
        "url": "https://arxiv.org/abs/1707.00364",
        "used_for": "Theorem 1.2: quartic elliptic torsion primes are at most 17, and sextic primes are at most 19 or equal to 37; used in the geometric [23], [29], and [31] exclusions",
    },
    "Khawaja2024": {
        "short": "Khawaja 2024", "year": 2024,
        "cite": "M. Khawaja, Torsion primes for elliptic curves over degree 8 number fields, Res. Number Theory 10 (2024), article 48.",
        "url": "https://doi.org/10.1007/s40993-024-00533-6",
        "used_for": "Theorem 1.2: elliptic torsion primes over degree-eight fields are at most 23; used in the geometric [29] and [31] exclusions",
    },
    "Clark2004": {
        "short": "Clark 2004", "year": 2004,
        "cite": "P. L. Clark, Bounds for torsion on abelian varieties with integral moduli, arXiv:math/0407264v2 (2004).",
        "url": "https://arxiv.org/abs/math/0407264",
        "used_for": "Theorem 5: possible rational torsion orders of abelian surfaces with everywhere potentially good reduction; excludes points of orders 23, 29, 31, 33, 34, and 35 in the CM square case",
    },
    "ClarkXarles2008": {
        "short": "Clark–Xarles 2008", "year": 2008,
        "cite": "P. L. Clark, X. Xarles, Local bounds for torsion points on abelian varieties, Canad. J. Math. 60 (2008), 532–555.",
        "url": "https://doi.org/10.4153/CJM-2008-026-x",
        "used_for": "Theorem 1.4: possible rational torsion orders of abelian surfaces over ℚ with everywhere anisotropic (e.g. potentially good) reduction, the published form of Clark 2004, Theorem 5; the CM square cases of the geometric exclusions",
    },
    "Beauville2010": {
        "short": "Beauville 2010", "year": 2010,
        "cite": "A. Beauville, Finite subgroups of PGL₂(K), in Vector bundles and complex geometry, Contemp. Math. 522, Amer. Math. Soc., 2010, 23–29 (arXiv:0909.3942).",
        "url": "https://arxiv.org/abs/0909.3942",
        "used_for": "Introduction and Proposition 1.1: the finite subgroups of PGL₂(ℚ) are cyclic of order 1, 2, 3, 4, 6 or dihedral of order 4, 6, 8, 12; used in the geometric exclusions",
    },
    "MilneAV2008": {
        "short": "Milne, Abelian varieties (2008)", "year": 2008,
        "cite": "J. S. Milne, Abelian varieties (v2.00), course notes, 2008.",
        "url": "https://www.jmilne.org/math/CourseNotes/AV.pdf",
        "used_for": "Theorem I.10.15 (Hom(A,B) ⊗ ℤ_ℓ → Hom(T_ℓA, T_ℓB) is injective) and Section I.13 (Weil pairings); used in the geometric exclusions",
    },
    "Kamienny1992": {
        "short": "Kamienny 1992", "year": 1992,
        "cite": "S. Kamienny, Torsion points on elliptic curves and q-coefficients of modular forms, Invent. Math. 109 (1992), 221–229.",
        "url": "https://doi.org/10.1007/BF01232025",
        "used_for": "Theorem 3.1: the torsion of an elliptic curve over a quadratic field has no prime divisor greater than 13; used in the geometric [17] exclusion",
    },
    "KenkuMomose1988": {
        "short": "Kenku–Momose 1988", "year": 1988,
        "cite": "M. A. Kenku, F. Momose, Torsion points on elliptic curves defined over quadratic fields, Nagoya Math. J. 109 (1988), 125–149.",
        "url": "https://doi.org/10.1017/S0027763000002816",
        "used_for": "Theorem (0.1): torsion of elliptic curves over quadratic fields; used in the geometric exclusions",
    },
    "LeFournNajman2020": {
        "short": "Le Fourn–Najman 2020", "year": 2020,
        "cite": "S. Le Fourn, F. Najman, Torsion of Q-curves over quadratic fields, Math. Res. Lett. 27 (2020), no. 1, 209–225 (arXiv:1803.03460).",
        "url": "https://arxiv.org/abs/1803.03460",
        "used_for": "Theorem 1.1 and Proposition 3.2: no ℚ-curve over a quadratic field has a point of order 11; used in the geometric [22] exclusion",
    },
    "QSimple2210Obstruction": {
        "short": "ℚ-simple geometric [2,2,10] exclusion proof (2026)", "year": 2026,
        "kind": "proof",
        "cite": "Rational 5-torsion and the 2-rank of geometrically split Jacobians, census proof of 11 November 2026. On a principally polarized abelian surface over Q that is simple over Q and geometrically split, a rational point of order 5 forces rational 2-torsion of rank at most 2: a point count at 3 for CM squares, residual representations at 5 for the endomorphism field, a Frobenius count modulo 8 for cyclic quartic endomorphism fields (where the 2-primary torsion has order at most four even without 5-torsion or a polarization), and, over the quadratic field of definition of the elliptic curves, Frobenius counts at inert primes against the quadratic points of X1(2,10), an elliptic curve of rank 0; Magma checks in qsimple_2210_checks.log.",
        "url": "proofs/qsimple-2210-obstruction.html",
        "used_for": "impossibility of [2,2,10], [2,2,20] and [2,2,2,10] in the geometrically split, simple-over-ℚ class, at every geometric splitting degree, and of every group with 5-torsion and 2-rank at least three in that class, including groups outside the census; with QSplitTwoRankObstruction, [2,2,2,10] on the whole geometrically split side; requires a principal polarization",
    },
    "QSimple40Obstruction": {
        "short": "ℚ-simple geometric [40] and [2,20] exclusion proof (2026)", "year": 2026,
        "kind": "proof",
        "cite": "Rational 5-torsion and the 2-primary torsion of geometrically split abelian surfaces, census proof of 14 November 2026. An abelian surface over Q that is simple over Q and geometrically split, with a rational point of order 5, has at most four rational points of 2-power order; no polarization is assumed. The CM case and the endomorphism fields that are not quadratic are those of the [2,2,10] proof; in the quadratic case an exact sequence through an elliptic curve and its conjugate, together with the absence of points of order 20 on elliptic curves over quadratic fields (Kenku–Momose), produces a curve with Z/2×Z/10 over the quadratic field, which the analysis of the quadratic points of X1(2,10) in the [2,2,10] proof excludes; Magma checks in qsimple_40_checks.log.",
        "url": "proofs/qsimple-40-obstruction.html",
        "used_for": "impossibility of [40] and [2,20] in the geometrically split, simple-over-ℚ class, at every geometric splitting degree, and of every group with 5-torsion and 2-primary part of order at least 8 in that class, including groups outside the census; it also removes the principal polarization hypothesis of the [2,2,10] exclusion",
    },
    "QSimple45Obstruction": {
        "short": "ℚ-simple geometric [45] exclusion proof (2026)", "year": 2026,
        "kind": "proof",
        "cite": "No rational point of order 45 on a geometrically split abelian surface simple over Q, census proof of 14 November 2026. Geometric squares are excluded without simplicity or a polarization, by an integral lattice lemma at 3 and the residual-representation lemmas of the order-30 and order-63 proofs. For nonisogenous geometric factors the principal polarization makes the conjugate elliptic curves over the quadratic field have torsion Z/15, every gluing degree reduces to a conjugate (3,3)-gluing, and two Kummer conditions on the 3-torsion are incompatible at every quadratic point of X1(15): a cyclotomic descent following Poonen and elliptic Chabauty over Q(zeta_5) leave only four parameters, where the conditions fail; Magma checks in qsimple_45_checks.log.",
        "url": "proofs/qsimple-45-obstruction.html",
        "used_for": "impossibility of [45], and of every group containing an element of order 45, in the geometrically split, simple-over-ℚ class, at every geometric splitting degree; requires a principal polarization",
    },
    "QSimple28Obstruction": {
        "short": "ℚ-simple geometric [28] and [2,14] exclusion proof (2026)", "year": 2026,
        "kind": "proof",
        "cite": "Rational 7-torsion forces 2-primary torsion of order at most 2 on principally polarized abelian surfaces that are geometrically split and simple over Q, census proof of 14 November 2026. In the CM case, reduction at a prime p ≢ ±1 mod 7 that is inert in the CM field gives a supersingular surface whose number of points is not divisible by 28; cyclic cubic and sextic endomorphism fields are those of the [2,28] proof. In the quadratic case a curve in the isogeny class of an elliptic factor has a point of order 14 over the quadratic field, so it comes from a quadratic point of X1(14), which lies in one of two families up to diamond operators. For a conjugate gluing, the descent of the gluing and a fourth rational 2-power point force two norm conditions that have no solutions on either family (Chabauty, and elliptic Chabauty over Q(zeta_7)^+); for a geometric square, the j-invariants have equal negative valuations above 3, so the Q-curve degree is a square and the conjugate gluing case applies; Magma checks in qsimple_28_checks.log",
        "url": "proofs/qsimple-28-obstruction.html",
        "used_for": "impossibility of [28] and [2,14] in the geometrically split, simple-over-ℚ class, at every geometric splitting degree, and of every group with 7-torsion and 2-primary part of order at least 4 in that class, including groups outside the census such as [84] and [2,42]; requires a principal polarization",
    },
    "QSimple612Obstruction": {
        "short": "ℚ-simple geometric [6,12], [3,24] and [2,6,6] exclusion proof (2026)", "year": 2026,
        "kind": "proof",
        "cite": "Rational torsion containing (Z/3)^2 forces 2-primary torsion of order at most 4 on principally polarized abelian surfaces that are geometrically split and simple over Q, census proof of 15 November 2026. Rational (Z/3)^2 is Lagrangian in A[3], so the 3-division field is a Kummer extension of Q(zeta_3) with Galois group U ⋊ C2; every elliptic curve and endomorphism is defined over it, the quadratic field of type (N), the CM field and the quadratic subfield of the endomorphism field are Q(sqrt(-3)), and the endomorphism field has Galois group C2 or D6. Type (N): a curve over Q(sqrt(-3)) with full 3-torsion and the exact sequence of the [2,2,14] proof; CM: reduction at an inert prime p ≡ 5, 7 (mod 12) shows that 72 does not divide the torsion order; D6: Frobenius of order 3 at p ≡ 3 (mod 4); C2: complex conjugation gives real multiplication, a Tate-curve valuation lemma gives potentially good reduction at 3, and an element of the inertia group at 3 squares to -1 on every Tate module, so it fixes at most four points of 2-power order; Magma checks in qsimple_612_checks.log",
        "url": "proofs/qsimple-612-obstruction.html",
        "used_for": "impossibility of [6,12], [3,24] and [2,6,6] in the geometrically split, simple-over-ℚ class, at every geometric splitting degree, and of every group with 3-rank 2 and 2-primary part of order at least 8 in that class, including groups outside the census such as [6,24], [12,12] and [2,6,12]; requires a principal polarization",
    },
    "QSimple96Obstruction": {
        "short": "ℚ-simple geometric [2,48], [2,2,24] and [2,2,2,12] exclusion proof (2026)", "year": 2026,
        "kind": "proof",
        "cite": "Rational 3-torsion and the 2-primary torsion of geometrically split abelian surfaces, census proof of 15 November 2026. An abelian surface over Q that is simple over Q and geometrically split, with a rational point of order 3, has at most 16 rational points of 2-power order; no polarization is assumed. No abelian surface over F_5 has 96 points, which settles the CM case. The elliptic curves with a subgroup Z/2×Z/12 of rational points are parametrized by the curve 24a4, whose points over Q(zeta_12) are cusps, and every such curve over a quadratic field is a base change from Q; with an exact sequence through an elliptic curve in the surface, this settles the cases in which that curve is defined over a quadratic field. Otherwise the surface is geometrically the square of a curve without CM: Frobenius elements of order 3, 4 or 6 in the Galois group of the endomorphism field are excluded by 32 dividing the number of points, and for the Klein four-group the Frobenius polynomials (X^2 ± p)^2 − c w^2 X^2 at the involutions force the endomorphism field to be Q(zeta_12); Magma checks in qsimple_96_checks.log.",
        "url": "proofs/qsimple-96-obstruction.html",
        "used_for": "impossibility of [2,48], [2,2,24] and [2,2,2,12] in the geometrically split, simple-over-ℚ class, at every geometric splitting degree, and of every group of order divisible by 96 in that class, including groups outside the census such as [96], [4,24] and [8,12]; no polarization is assumed",
    },
    "Najman2010": {
        "short": "Najman 2010", "year": 2010,
        "cite": "F. Najman, Complete classification of torsion of elliptic curves over quadratic cyclotomic fields, J. Number Theory 130 (2010), 1964–1968 (arXiv:1005.0560).",
        "url": "https://doi.org/10.1016/j.jnt.2009.12.008",
        "used_for": "Theorem 2(ii): no elliptic curve over Q(√−3) has a point of order 15; used in the [45] exclusion",
    },
    "Poonen1998": {
        "short": "Poonen 1998", "year": 1998,
        "cite": "B. Poonen, Some Diophantine equations of the form x^n + y^n = z^m, Acta Arith. 86 (1998), 193–205.",
        "url": "https://doi.org/10.4064/aa-86-3-193-205",
        "used_for": "Section 4: the cyclotomic descent followed in the [45] exclusion",
    },
    "Kubert1976": {
        "short": "Kubert 1976", "year": 1976,
        "cite": "D. S. Kubert, Universal bounds on the torsion of elliptic curves, Proc. London Math. Soc. (3) 33 (1976), 193–237.",
        "url": "https://doi.org/10.1112/plms/s3-33.2.193",
        "used_for": "Table 3: the normal form of elliptic curves with a point of order 10, used for the quadratic points of X1(2,10) in the [2,2,10] exclusion",
    },
    "Knapp1992": {
        "short": "Knapp 1992", "year": 1992,
        "cite": "A. W. Knapp, Elliptic Curves, Mathematical Notes 40, Princeton University Press, 1992.",
        "url": "https://doi.org/10.1515/9780691186900",
        "used_for": "Theorem 4.2 (pp. 85–87): over a field of characteristic not 2 or 3, a rational point of an elliptic curve with full rational 2-torsion is divisible by 2 iff its differences with the 2-torsion abscissae are squares; used in the [2,2,10] exclusion",
    },
    "Milne1972": {
        "short": "Milne 1972", "year": 1972,
        "cite": "J. S. Milne, On the arithmetic of abelian varieties, Invent. Math. 17 (1972), 177–190.",
        "url": "https://doi.org/10.1007/BF01425446",
        "used_for": "§1: Weil restriction of scalars of abelian varieties and its ℓ-adic representations; used in the [2,2,10] exclusion",
    },
    "BourdonClark2020": {
        "short": "Bourdon–Clark 2020", "year": 2020,
        "cite": "A. Bourdon, P. L. Clark, Torsion points and isogenies on CM elliptic curves, J. London Math. Soc. (2) 102 (2020), no. 2, 580–622 (arXiv:1906.07121).",
        "url": "https://arxiv.org/abs/1906.07121",
        "used_for": "Theorem 4.1: degrees of CM points of prime order; used in the CM cases of the geometric exclusions",
    },
    "SerreTate1968": {
        "short": "Serre–Tate 1968", "year": 1968,
        "cite": "J.-P. Serre, J. Tate, Good reduction of abelian varieties, Ann. of Math. (2) 88 (1968), 492–517.",
        "url": "https://doi.org/10.2307/1970722",
        "used_for": "the Néron–Ogg–Shafarevich criterion (Theorem 1, Corollary 2), reduction of prime-to-p torsion (Lemma 2), potential good reduction of CM abelian varieties (Theorem 6), good reduction over a totally ramified extension (p. 498); used in the CM cases of the geometric exclusions",
    },
    "Tate1966": {
        "short": "Tate 1966", "year": 1966,
        "cite": "J. Tate, Endomorphisms of abelian varieties over finite fields, Invent. Math. 2 (1966), 134–144.",
        "url": "https://doi.org/10.1007/BF01404549",
        "used_for": "Theorem 2(c): over a finite field, Q ⊗ End(B) = Q[π] exactly when the characteristic polynomial of Frobenius has no multiple root; used in the CM square case of the ℚ-simple [30] exclusion",
    },
    "DEvHMZB2021": {
        "short": "Derickx–Etropolski–van Hoeij–Morrow–Zureick-Brown 2021", "year": 2021,
        "cite": "M. Derickx, A. Etropolski, M. van Hoeij, J. S. Morrow, D. Zureick-Brown, Sporadic cubic torsion, Algebra Number Theory 15 (2021), 1837–1864 (arXiv:2007.13929).",
        "url": "https://doi.org/10.2140/ant.2021.15.1837",
        "used_for": "Theorem A: torsion of elliptic curves over cubic fields (no point of order 26 or 39; the only cubic points of order 21 come from 162b1 over ℚ(ζ₉)⁺, Section 6.2 of arXiv v2); used in the geometric [26] and [39] and the ℚ-simple [63] exclusions",
    },
    "Faltings1983": {
        "short": "Faltings 1983", "year": 1983,
        "cite": "G. Faltings, Endlichkeitssätze für abelsche Varietäten über Zahlkörpern, Invent. Math. 73 (1983), 349–366; Erratum, Invent. Math. 75 (1984), 381.",
        "url": "https://doi.org/10.1007/BF01388432",
        "used_for": "§5, Satz 3, Satz 4 and Korollar 1: semisimplicity of V_ℓ and the Tate conjecture for homomorphisms; used in the cyclic sextic case of the geometric [26] and [39] exclusion",
    },
    "BBDN2014": {
        "short": "Bosman–Bruin–Dujella–Najman 2014", "year": 2014,
        "cite": "J. Bosman, P. Bruin, A. Dujella, F. Najman, Ranks of elliptic curves with prescribed torsion over number fields, Int. Math. Res. Not. IMRN 2014, no. 11, 2885–2923 (arXiv:1201.0252).",
        "url": "https://doi.org/10.1093/imrn/rnt013",
        "used_for": "Theorem 11(1), Lemmas 12 and 13, Theorem 9(1) and §4.1 of arXiv:1201.0252v1 give the input for the ℚ-simple [13] exclusion. Theorem 9(3) and §4 give the isogeny to the conjugate for quadratic elliptic curves with an 18-point, used for [54].",
    },
    "Vukorepa2022": {
        "short": "Vukorepa 2022", "year": 2022,
        "cite": "B. Vukorepa, Isogenies over quadratic fields of elliptic curves with rational j-invariant, arXiv:2203.10672v1 (2022).",
        "url": "https://arxiv.org/abs/2203.10672",
        "used_for": "Theorem 1: cyclic isogeny degrees over quadratic fields of non-CM elliptic curves with rational j-invariant; used in the ℚ-simple [13] exclusion",
    },
    "Box2021": {
        "short": "Box 2021", "year": 2021,
        "cite": "J. Box, Quadratic points on modular curves with infinite Mordell–Weil group, Math. Comp. 90 (2021), 321–343 (arXiv:1906.05206).",
        "url": "https://doi.org/10.1090/mcom/3547",
        "used_for": "§4.5: the quadratic points on X₀(65), an input of Vukorepa 2022, Theorem 1; used in the ℚ-simple [13] exclusion",
    },
    "Kenku1979": {
        "short": "Kenku 1979", "year": 1979,
        "cite": "M. A. Kenku, The modular curve X₀(39) and rational isogeny, Math. Proc. Cambridge Philos. Soc. 85 (1979), 21–23.",
        "url": "https://doi.org/10.1017/S0305004100055444",
        "used_for": "no rational cyclic 39-isogeny (also checked in qsimple_13_x0_39.log); used in the ℚ-simple [13] exclusion",
    },
    "Kenku1980": {
        "short": "Kenku 1980", "year": 1980,
        "cite": "M. A. Kenku, The modular curve X₀(169) and rational isogeny, J. London Math. Soc. (2) 22 (1980), 239–244.",
        "url": "https://doi.org/10.1112/jlms/s2-22.2.239",
        "used_for": "no rational cyclic 169-isogeny; used in the ℚ-simple [13] exclusion",
    },
    "Elkies2004": {
        "short": "Elkies 2004", "year": 2004,
        "cite": "N. D. Elkies, On elliptic K-curves, in Modular curves and abelian varieties, Progr. Math. 224, Birkhäuser, Basel, 2004, 81–91.",
        "url": "https://doi.org/10.1007/978-3-0348-7919-4_6",
        "used_for": "the reduction of a quadratic K-curve to one isomorphic to its conjugate (credited in the ℚ-simple [13] proof, which gives the argument in full)",
    },
    "HLP2000": {
        "short": "Howe–Leprévost–Poonen 2000", "year": 2000,
        "cite": "E. W. Howe, F. Leprévost, B. Poonen, Large torsion subgroups of split Jacobians of curves of genus two or three, Forum Math. 12 (2000), 315–364 (arXiv:math/9809210).",
        "url": "https://arxiv.org/abs/math/9809210",
        "used_for": "Theorem 1 / Table 1: families of genus-2 curves over ℚ with split Jacobians whose torsion contains G, for 20 groups (excerpt in data/knowledge/sources/HLP2000_Theorem1_Table1.txt); seed curves of Table 2; Prop. 4 (the (2,2)-gluing), Prop. 12 (gain of torsion) and the families of §3.5–3.7, used by the split certificates of 2026-10-19",
    },
    "BSSVY": {
        "short": "LMFDB (BSSVY 2016)", "year": 2016,
        "cite": "A. R. Booker, J. Sijsling, A. V. Sutherland, J. Voight, D. Yasaki, A database of genus-2 curves over the rational numbers, LMS J. Comput. Math. 19(A) (2016), 235–254.",
        "url": "https://www.lmfdb.org/Genus2Curve/Q/",
        "used_for": "seed curves taken from the LMFDB",
    },
    "BookerSutherland": {
        "short": "Booker–Sutherland", "year": 2026,
        "cite": "A. R. Booker and A. V. Sutherland, Genus 2 curves of small conductor, in preparation; preliminary data in the alpha version of the LMFDB.",
        "url": "https://alpha.lmfdb.org/Genus2Curve/Q/",
        "used_for": "seed curves taken from the extended database",
    },
    "Sutherland2026pc": {
        "short": "Sutherland 2026 (personal communication)", "year": 2026,
        "cite": "A. V. Sutherland, personal communication to F. Najman (November 2026): the curve y² + (x² + x)y = 9x⁶ + 111x⁵ + 279x⁴ − 485x³ − 282x² + 1836x + 1456, with J(ℚ)_tors ≅ ℤ/2 ⊕ ℤ/22 and End(J_ℚ̄) = ℤ. Torsion, End(J_ℚ̄) = ℤ and the conductor checked here (data/knowledge/sources/sutherland_2_22_check.log).",
        "url": "data/knowledge/sources/sutherland_2_22_check.log",
        "used_for": "the [2,22] example without real multiplication (note on the simple [2,22] row of the ∞ column)",
    },
    "LMFDB": {
        "short": "LMFDB", "year": 2026,
        "cite": "The LMFDB Collaboration, The L-functions and modular forms database, https://www.lmfdb.org, 2026.",
        "url": "https://www.lmfdb.org",
        "used_for": "links from the curves to their LMFDB home pages",
    },
    "Ogg1973": {"short": "Ogg 1973", "year": 1973, "cite": "A. Ogg, Rational points on certain elliptic modular curves, in Proc. Sympos. Pure Math. XXIV, AMS, 1973, 221–231.", "url": "", "used_for": "seed curves"},
    "MazurTate1973": {"short": "Mazur–Tate 1973", "year": 1973, "cite": "B. Mazur and J. Tate, Points of order 13 on elliptic curves, Invent. Math. 22 (1973), 41–49.", "url": "https://doi.org/10.1007/BF01425572", "used_for": "the [19] split curve J₁(13)"},
    "Flynn1990": {"short": "Flynn 1990", "year": 1990, "cite": "E. V. Flynn, Large rational torsion on abelian varieties, J. Number Theory 36 (1990), 257–265.", "url": "https://doi.org/10.1016/0022-314X(90)90089-A", "used_for": "seed curves"},
    "Flynn1991": {"short": "Flynn 1991", "year": 1991, "cite": "E. V. Flynn, Sequences of rational torsions on abelian varieties, Invent. Math. 106 (1991), 433–442.", "url": "https://doi.org/10.1007/BF01243919", "used_for": "seed curves"},
    "Leprevost1991a": {"short": "Leprévost 1991 (order 13)", "year": 1991, "cite": "F. Leprévost, Famille de courbes de genre 2 munies d'une classe de diviseurs rationnels d'ordre 13, C. R. Acad. Sci. Paris Sér. I Math. 313 (1991), 451–454.", "url": "", "used_for": "seed curves; the family with a class of order 13"},
    "Leprevost1991": {"short": "Leprévost 1991 (orders 15, 17, 19, 21)", "year": 1991, "cite": "F. Leprévost, Familles de courbes de genre 2 munies d'une classe de diviseurs rationnels d'ordre 15, 17, 19 ou 21, C. R. Acad. Sci. Paris Sér. I Math. 313 (1991), 771–774.", "url": "", "used_for": "seed curves; the families with classes of order 15, 17, 19, 21"},
    "Leprevost1993": {"short": "Leprévost 1993", "year": 1993, "cite": "F. Leprévost, Points rationnels de torsion de jacobiennes de certaines courbes de genre 2, C. R. Acad. Sci. Paris Sér. I 316 (1993), 819–821.", "url": "", "used_for": "seed curves"},
    "Leprevost1995": {"short": "Leprévost 1995", "year": 1995, "cite": "F. Leprévost, Jacobiennes de certaines courbes de genre 2: torsion et simplicité, J. Théor. Nombres Bordeaux 7 (1995), 283–306.", "url": "https://doi.org/10.5802/jtnb.144", "used_for": "seed curves; the curve C₃ (p. 303), census 3.9.c; its [3,9] family C_t is geometrically split for every t (leprevost_3_9_split.log), so it does not date the geometrically simple [3,9]"},
    "Leprevost1997": {"short": "Leprévost 1997", "year": 1997, "cite": "F. Leprévost, Sur certains sous-groupes de torsion de jacobiennes de courbes hyperelliptiques de genre g ≥ 1, Manuscripta Math. 92 (1997), 47–63.", "url": "https://doi.org/10.1007/BF02678180", "used_for": "seed curves"},
    "Elkies2002": {"short": "Elkies 2002", "year": 2002, "cite": "N. D. Elkies, Curves of genus 2 over ℚ whose Jacobians are absolutely simple abelian surfaces with torsion points of high order, https://people.math.harvard.edu/~elkies/g2_tors.html, 2001–2002, updated 2010.", "url": "https://people.math.harvard.edu/~elkies/g2_tors.html", "used_for": "seed curves; the order-32 component"},
    "Elkies2024": {"short": "Elkies 2024", "year": 2024, "cite": "N. D. Elkies, Families of genus-2 curves with 5-torsion, in LuCaNT: LMFDB, Computation, and Number Theory, Contemp. Math. 796, AMS, 2024, 165–185.", "url": "https://doi.org/10.1090/conm/796", "used_for": "the two-parameter [2,2,2,10] family and the 5-torsion chart behind the [2,10], [2,2,10] families"},
    "Howe2015": {"short": "Howe 2015", "year": 2015, "cite": "E. W. Howe, Genus-2 Jacobians with torsion points of large order, Bull. London Math. Soc. 47 (2015), 127–135.", "url": "https://doi.org/10.1112/blms/bdu107", "used_for": "seed curves; Theorem 3.2 / Remark 3.3: a family of genus-2 curves whose Jacobians have a rational point of order 48, parametrised by an elliptic curve of rank 2 (split, by 2-gluing); Theorems 3.1, 3.2 and Remark 3.3, the family of the split [48] certificate (family_48_split_certificate.log)"},
    "PP2012": {"short": "Platonov–Petrunin 2012a", "year": 2012, "cite": "V. P. Platonov and M. M. Petrunin, New orders of torsion points in Jacobians of curves of genus 2 over the rational number field, Dokl. Math. 85 (2012), 286–288.", "url": "https://doi.org/10.1134/S1064562412020330", "used_for": "seed curves"},
    "PP2012b": {"short": "Platonov–Petrunin 2012b", "year": 2012, "cite": "V. P. Platonov and M. M. Petrunin, On the torsion problem in Jacobians of curves of genus 2 over the rational number field, Dokl. Math. 86 (2012), 642–643.", "url": "https://doi.org/10.1134/S1064562412050304", "used_for": "seed curves"},
    "PP2015": {"short": "Platonov–Petrunin 2015", "year": 2015, "cite": "V. P. Platonov and M. M. Petrunin, New curves of genus 2 over the field of rational numbers whose Jacobians contain torsion points of high order, Dokl. Math. 91 (2015), 220–221.", "url": "https://doi.org/10.1134/S1064562415020325", "used_for": "seed curves; f₂₈,₂ (p. 221) is census 2.28.a, the first known geometrically simple curve with torsion [2,28]"},
    "PZP2013": {"short": "Platonov–Zhgun–Petrunin 2013", "year": 2013, "cite": "V. P. Platonov, V. S. Zhgun, M. M. Petrunin, On the simplicity of Jacobians for hyperelliptic curves of genus 2 over the field of rational numbers with torsion points of high order, Dokl. Math. 87 (2013), 318–321.", "url": "https://doi.org/10.1134/S1064562413030216", "used_for": "seed curves; Theorem 5: the Jacobian of Leprévost's C₃ (census 3.9.c) is not absolutely simple"},
    "PlatonovFedorov2018": {"short": "Platonov–Fedorov 2018", "year": 2018, "cite": "V. P. Platonov and G. V. Fedorov, An infinite family of curves of genus 2 over the field of rational numbers whose Jacobian varieties contain rational points of order 28, Dokl. Math. 98 (2018), 468–471 (Russian original: Dokl. Akad. Nauk 482 (2018), no. 4, 385–388).", "url": "https://doi.org/10.1134/S1064562418060182", "used_for": "Theorem 2, formula (8): a one-parameter family with a rational point of order 28, certified for simple [28] in family_28_certificate.log"},
    "Platonov2014": {"short": "Platonov 2014", "year": 2014, "cite": "V. P. Platonov, Number-theoretic properties of hyperelliptic fields and the torsion problem in Jacobians of hyperelliptic curves over the rational number field, Russian Math. Surveys 69 (2014), no. 1, 1–34.", "url": "https://doi.org/10.1070/RM2014v069n01ABEH004877", "used_for": "seed curves"},
    "BFT2014": {"short": "Bruin–Flynn–Testa 2014", "year": 2014, "cite": "N. Bruin, E. V. Flynn, D. Testa, Descent via (3,3)-isogeny on Jacobians of genus 2 curves, Acta Arith. 165 (2014), 201–223.", "url": "https://doi.org/10.4064/aa165-3-1", "used_for": "seed curve; Theorem 6, the rational parametrization behind the [3,3] and [3,6] families"},
    "Nicholls2018": {"short": "Nicholls 2018", "year": 2018, "cite": "C. Nicholls, Descent methods and torsion on Jacobians of higher genus curves, DPhil thesis, University of Oxford, 2018.", "url": "https://doi.org/10.5287/ora-z58j05keq", "used_for": "seed curve ([25]); the family Λ₃₃₄ with a marked (ℤ/4)² (the [2,4,4] certificate)"},
    "costa": {"short": "Costa et al. (ModularAbelianSurfaces)", "year": 2022, "cite": "E. Costa, N. D. Elkies, S. Hashimoto, A. Jha, K. Martin, B. Poonen, J. Voight, ModularAbelianSurfaces GitHub repository, https://github.com/edgarcosta/ModularAbelianSurfaces, 2022.", "url": "https://github.com/edgarcosta/ModularAbelianSurfaces", "used_for": "the [31] curve (attached to the newform 1830.2.a.q)"},
    "EpochAI": {"short": "Epoch AI 2026", "year": 2026, "cite": "Epoch AI, A genus 2 curve over the rationals with a rational torsion point of prime order at least 31, https://epoch.ai/frontiermath/open-problems/genus-2-jacobian-torsion, 2026.", "url": "https://epoch.ai/frontiermath/open-problems/genus-2-jacobian-torsion", "used_for": "identification of the [31] curve"},
    "AlessandriCoppola": {"short": "Alessandrì–Coppola 2026", "year": 2026, "cite": "J. Alessandrì and N. Coppola, Torsion points on GL₂-type abelian varieties, arXiv:2602.21047 (2026).", "url": "https://arxiv.org/abs/2602.21047", "used_for": "the 31-torsion candidate 1830.2.a.q"},
    "DaowsudSchmidt": {"short": "Daowsud–Schmidt 2018", "year": 2018, "cite": "K. Daowsud and T. A. Schmidt, Continued fractions for rational torsion, J. Number Theory 189 (2018), 115–130; corrigendum J. Number Theory 246 (2023), 326–327.", "url": "https://doi.org/10.1016/j.jnt.2017.11.014", "used_for": "the order-11 family (and Flynn's older order-11 family quoted there)"},
    "KuruSadek": {"short": "Kuru–Sadek 2024", "year": 2024, "cite": "H. Kuru and M. Sadek, Quadratic torsion orders on Jacobian varieties, arXiv:2410.14455 (2024).", "url": "https://arxiv.org/abs/2410.14455", "used_for": "the order-23 family (genus-2 specialization)"},
    "Choudhry": {"short": "Choudhry 2016", "year": 2016, "cite": "A. Choudhry, Equal sums of like powers with minimum number of terms, Integers 16 (2016), Paper No. A77.", "url": "", "used_for": "the genus-1 curve on the [2,2,2,12] surface (Theorem 3.3 of BNSS2026)"},
    "Stoll1999": {"short": "Stoll 1999", "year": 1999, "cite": "M. Stoll, On the height constant for curves of genus two, Acta Arith. 90 (1999), 183–201.", "url": "https://doi.org/10.4064/aa-90-2-183-201", "used_for": "the algorithm behind Magma's TorsionSubgroup for genus-2 Jacobians over ℚ"},
    "MullerStoll2016": {"short": "Müller–Stoll 2016", "year": 2016, "cite": "J. S. Müller and M. Stoll, Canonical heights on genus-2 Jacobians, Algebra Number Theory 10 (2016), 2153–2234; errata, published online 2023.", "url": "https://doi.org/10.2140/ant.2016.10.2153", "used_for": "the height bounds used by Magma's TorsionSubgroup"},
    "Zywina2022": {"short": "Zywina 2022", "year": 2022, "cite": "D. Zywina, Determining monodromy groups of abelian varieties, Res. Number Theory 8 (2022), article 89.", "url": "https://doi.org/10.1007/s40993-022-00391-0", "used_for": "background for the Frobenius criteria (End = ℤ certificates in the Genus2Torsion scripts; not used here)"},
    "Lombardo2019": {"short": "Lombardo 2019", "year": 2019, "cite": "D. Lombardo, Computing the geometric endomorphism ring of a genus-2 Jacobian, Math. Comp. 88 (2019), 889–929.", "url": "https://doi.org/10.1090/mcom/3358", "used_for": "the endomorphism-algebra criterion cited by the paper for geometric simplicity"},
    "Magma": {"short": "Magma", "year": 2026, "cite": "W. Bosma, J. J. Cannon, C. Fieker, A. Steel (eds.), Handbook of Magma functions, Edition 2.29 (2026).", "url": "http://magma.maths.usyd.edu.au/magma/", "used_for": "all verifications (TorsionSubgroup, RichelotIsogenousSurfaces, AutomorphismGroup, EulerFactor, Conductor)"},
}

assert all("year" in v for v in SOURCES.values()), [k for k, v in SOURCES.items() if "year" not in v]


# Reasons and literature for the exclusions of 21 October and 10 November 2026, keyed by the group they were proved for.
GSPLIT_REASON = {
    "17": "A geometrically split abelian surface over ℚ has no rational point of order 17. The proof applies to every geometric splitting degree.",
    "22": "A geometrically split abelian surface over ℚ has no rational point of order 22. The proof applies to every geometric splitting degree.",
    "26": "A geometrically split abelian surface over ℚ has no rational point of order 26 or 39. The proof applies to every geometric splitting degree.",
    "13": "A geometrically split genus-2 Jacobian over ℚ with a rational point of order 13 is not simple over ℚ. The proof applies to every geometric splitting degree and uses the principal polarization.",
    "30": "A geometrically split abelian surface that is simple over ℚ has no rational point of order 30. The proof applies to every geometric splitting degree and requires simplicity over ℚ.",
    "63": "A geometrically split abelian surface that is simple over ℚ has no rational point of order 63. The proof applies to every geometric splitting degree and requires simplicity over ℚ.",
    "2.2.14": "If a geometrically split abelian surface over ℚ is simple over ℚ and has a rational point of order 7, its rational 2-torsion has rank at most 2. The proof applies to every geometric splitting degree and requires simplicity over ℚ.",
    "p.p": "If a geometrically split abelian surface over ℚ is simple over ℚ, its rational p-torsion has rank at most 1 for every prime p ≥ 5. The proof applies to every geometric splitting degree and requires simplicity over ℚ.",
    "2.2.10": "A principally polarized abelian surface over ℚ that is simple over ℚ and geometrically split has rational 2-rank at most 2 if it has a rational point of order 5. This group has 5-torsion and 2-rank at least three, so it is impossible in that class at every geometric splitting degree.",
    "40": "An abelian surface over ℚ that is simple over ℚ and geometrically split has at most four rational points of 2-power order if it has a rational point of order 5. This group has 5-torsion and a 2-primary part of order at least eight, so it is impossible in that class at every geometric splitting degree.",
    "45": "A principally polarized abelian surface over ℚ that is simple over ℚ and geometrically split has no rational point of order 45. The proof applies to every geometric splitting degree and requires simplicity over ℚ.",
    "28": "A principally polarized abelian surface over ℚ that is simple over ℚ and geometrically split has at most two rational points of 2-power order if it has a rational point of order 7. This group has 7-torsion and a 2-primary part of order at least four, so it is impossible in that class at every geometric splitting degree.",
    "6.12": "A principally polarized abelian surface over ℚ that is simple over ℚ and geometrically split has at most four rational points of 2-power order if its rational torsion contains (ℤ/3)². This group contains (ℤ/3)² and has a 2-primary part of order at least eight, so it is impossible in that class at every geometric splitting degree.",
    "2.48": "An abelian surface over ℚ that is simple over ℚ and geometrically split has at most 16 rational points of 2-power order if it has a rational point of order 3. This group has 3-torsion and a 2-primary part of order at least 32, so it is impossible in that class at every geometric splitting degree.",
}
GSPLIT_REASON["16.16"] = "A principally polarized abelian surface over ℚ that is geometrically split has no rational torsion subgroup containing [16,16], [8,32] or [2,8,16]. The proof applies at every geometric splitting degree, both to surfaces split over ℚ and to surfaces simple over ℚ."
GSPLIT_REASON["2.2.64"] = "A principally polarized abelian surface over ℚ that is geometrically split has rational 2-primary torsion of exponent at most 64, and a rational point of order 64 forces its full rational torsion to be [64] or [2,64]. This group has a point of order 64 and is neither, so it is impossible at every geometric splitting degree, both for surfaces split over ℚ and for surfaces simple over ℚ."
GSPLIT_SOURCES = {"16.16": ["QSplitOrder256Obstruction", "Najman2010", "Mazur1977", "SerreTate1968"], "2.2.64": ["QSplitOrder256Obstruction", "Mazur1977", "Kamienny1992", "KenkuMomose1988", "BruinNajman2017", "SerreTate1968"], "17": ["Mazur1977", "Kamienny1992", "SerreTate1968"], "22": ["Mazur1977", "KenkuMomose1988", "LeFournNajman2020", "BourdonClark2020"], "26": ["Mazur1977", "KenkuMomose1988", "DEvHMZB2021", "DNQuartic2025", "Faltings1983", "SerreTate1968", "Clark2004", "ClarkXarles2008"], "13": ["BBDN2014", "Vukorepa2022", "Box2021", "Mazur1977", "Kenku1979", "Kenku1980", "Faltings1983", "SerreTate1968", "Tate1966"], "30": ["DNQuartic2025", "SerreTate1968", "Tate1966", "Mazur1977", "KenkuMomose1988", "ClarkXarles2008", "Clark2004"], "63": ["KenkuMomose1988", "Mazur1977", "DEvHMZB2021", "SerreTate1968", "Clark2004", "ClarkXarles2008"], "2.2.14": ["QSimple63Obstruction", "KenkuMomose1988", "SerreTate1968", "GeometricLargePrimeSplitting"], "p.p": ["Beauville2010", "MilneAV2008"], "2.2.10": ["QSimple63Obstruction", "QSimple2214Obstruction", "Kubert1976", "Knapp1992", "Milne1972", "SerreTate1968", "Mazur1977"], "40": ["QSimple2210Obstruction", "QSimple2214Obstruction", "QSimple63Obstruction", "KenkuMomose1988", "SerreTate1968"], "45": ["QSimple30Obstruction", "QSimple63Obstruction", "KenkuMomose1988", "Kamienny1992", "Najman2010", "Poonen1998", "Mazur1977", "Kubert1976", "SerreTate1968"], "28": ["QSimple228Obstruction", "QSimple2214Obstruction", "QSimple63Obstruction", "QSimple40Obstruction", "KenkuMomose1988", "Kubert1976", "SerreTate1968"], "6.12": ["QSimple63Obstruction", "QSimple2214Obstruction", "QSimple2210Obstruction", "QSimple45Obstruction", "KenkuMomose1988", "Kamienny1992", "Najman2010", "SerreTate1968", "Tate1966"], "2.48": ["QSimple63Obstruction", "QSimple612Obstruction", "QSimple2214Obstruction", "QSimple2210Obstruction", "QSimple40Obstruction", "Kubert1976", "SerreTate1968"]}


# gsplit proofs that need simplicity over ℚ (the others apply to every geometrically split surface)
QSIMPLE_ONLY = {"QSimple13Obstruction", "QSimple2210Obstruction", "QSimple2214Obstruction", "QSimple28Obstruction", "QSimple40Obstruction", "QSimple612Obstruction", "QSimple96Obstruction", "QSimple45Obstruction", "QSimple228Obstruction", "QSimple30Obstruction", "QSimple35Obstruction", "QSimple63Obstruction",
                "QSimpleRankTwoObstruction", "QSimple88Obstruction", "QSimple432Obstruction"}


# These exact groups need no census row for the exclusion to apply to a future entry.
# This is a qsplit result only, and makes no existence assertion for rank-four groups.
# Open split-over-Q groups with proved necessary conditions (notes only, not exclusions).
QSPLIT_CONDITION_KEYS = frozenset({"25", "32", "2.28", "2.2.20", "2.2.2.12"})

QSPLIT_ORDER256_EXCLUSIONS = frozenset({
    "4.64", "8.32", "16.16", "2.2.64", "2.4.32", "2.8.16",
})
GEOMETRIC_SEVEN_EXCLUSIONS = frozenset({
    "4.20", "2.80", "4.40", "2.96", "4.48", "8.24", "2.2.48",
})

# Geometric results of 12 December 2026 (no census rows): these exact groups are impossible in the
# geometrically split, simple-over-ℚ class too, and [2,2,4,12] in the split-over-ℚ class too.
GEOMETRIC_ORDER256_EXCLUSIONS = frozenset({"16.16", "8.32", "2.8.16"})
# A rational point of order 64 on a geometrically split surface forces full torsion [64] or [2,64].
EXPONENT64_ALLOWED = frozenset({"64", "2.64"})
# On a geometrically split surface, 56 | #torsion forces splitting over ℚ and torsion [56], [2,28] or [2,56].
QSPLIT_56_ALLOWED = frozenset({"56", "2.28", "2.56"})
# Corollary 7 of the 27-torsion proof gives necessary conditions on the full group.
SPLIT_81_ORDER_ALLOWED = frozenset({"81", "3.27", "9.9"})
SPLIT_27_POINT_ALLOWED = frozenset({"27", "54", "108", "2.54", "3.27", "81"})


def exclusions_record(key: str) -> dict:
    """Class-specific impossibility, separate from existence and infinitude records."""
    # All prime divisors of the order occur in the last invariant factor.
    invariants = [int(n) for n in key.split(".")] if key != "1" else []
    exponent = invariants[-1] if invariants else 1
    order = 1
    for n in invariants:
        order *= n
    remaining = exponent
    for prime in (2, 3, 5, 7):
        while remaining > 1 and remaining % prime == 0:
            remaining //= prime

    def rank(p):
        return sum(1 for n in invariants if n % p == 0)

    def record(proof, reason, sources):
        return {"reason": reason, "sources": [proof] + sources, "proof_url": SOURCES[proof]["url"]}

    exclusions = {}
    if remaining > 1:
        exclusions["qsplit"] = record(
            "QSplitPrimeObstruction",
            "A Jacobian split over ℚ has no rational torsion of prime order greater than 7, by Mazur's theorem applied to an elliptic subvariety and its elliptic quotient.",
            ["Mazur1977"])
    elif (order % 7 == 0 and rank(2) >= 3) or (rank(2) == 4 and (order % 5 == 0 or order % 7 == 0)):
        exclusions["qsplit"] = record(
            "QSplitTwoRankObstruction",
            "A Jacobian split over ℚ contains an elliptic curve over ℚ with an elliptic quotient over ℚ. By Mazur's theorem, a rational point of order 7 then forces rational 2-rank at most 2, and rational 2-rank 4 excludes rational points of orders 5 and 7.",
            ["Mazur1977"])
    elif key in QSPLIT_ORDER256_EXCLUSIONS:
        exclusions["qsplit"] = record(
            "QSplitOrder256Obstruction",
            "A principally polarized abelian surface split over ℚ with rational torsion of order 256 has full rational 2-torsion. This exact group has fewer than four generators, so it is impossible at every splitting degree.",
            ["Mazur1977", "Olson1974", "RouseZureickBrown2015", "BruinDoerksen2011"])
    elif key == "2.2.4.12":
        exclusions["qsplit"] = record(
            "Geometric256Obstruction",
            "A Jacobian split over ℚ with rational torsion containing [2,2,4,12] has torsion order 192 = 16·12 equal to the product of the torsion orders of two complementary elliptic curves over ℚ, so by Mazur's theorem one of them has torsion [2,8] and gives a rational point of order 8, which [2,2,4,12] does not have.",
            ["Mazur1977"])
    elif exponent % 64 == 0 and key not in EXPONENT64_ALLOWED:
        exclusions["qsplit"] = record(
            "GeometricExponent64Obstruction",
            "By Mazur's theorem a Jacobian split over ℚ has rational 2-primary torsion of exponent at most 64, and a rational point of order 64 forces both complementary elliptic curves to have points of order 8 and no odd torsion; with the order-256 theorem, its full rational torsion is [64] or [2,64].",
            ["Mazur1977", "QSplitOrder256Obstruction"])
    elif exponent % 7 == 0 and order % 8 == 0 and key not in QSPLIT_56_ALLOWED:
        exclusions["qsplit"] = record(
            "GeometricLargePrimeSplitting",
            "A Jacobian split over ℚ contains an elliptic curve over ℚ with an elliptic quotient over ℚ. By Mazur's theorem, a rational point of order 7 forces one of them to have torsion [7] and the other to carry the whole rational 2-primary torsion, so if 56 divides the torsion order the full rational torsion is [56], [2,28] or [2,56]. This group is none of them.",
            ["Mazur1977"])
    if exponent % 23 == 0 or exponent % 29 == 0:
        exclusions["gsplit"] = record(
            "Geometric2329Obstruction",
            "A geometrically split abelian surface over ℚ has no rational point of order 23 or 29. The proof applies to every geometric splitting degree.",
            ["DKSS2023", "Khawaja2024", "Clark2004", "ClarkXarles2008"])
    elif exponent % 31 == 0:
        exclusions["gsplit"] = record(
            "Geometric31Obstruction",
            "A geometrically split abelian surface over ℚ has no rational point of order 31. The proof applies to every geometric splitting degree.",
            ["DKSS2023", "Khawaja2024", "Clark2004", "ClarkXarles2008"])
    elif exponent % 33 == 0 or exponent % 34 == 0:
        exclusions["gsplit"] = record(
            "Geometric3334Obstruction",
            "A geometrically split abelian surface over ℚ has no rational point of order 33 or 34. The proof applies to every geometric splitting degree.",
            ["Mazur1977", "DNQuartic2025", "Clark2004", "ClarkXarles2008"])
    elif exponent % 17 == 0:
        exclusions["gsplit"] = record("Geometric17Obstruction", GSPLIT_REASON["17"], GSPLIT_SOURCES["17"])
    elif exponent % 22 == 0:
        exclusions["gsplit"] = record("Geometric22Obstruction", GSPLIT_REASON["22"], GSPLIT_SOURCES["22"])
    elif exponent % 26 == 0 or exponent % 39 == 0:
        exclusions["gsplit"] = record("Geometric2639Obstruction", GSPLIT_REASON["26"], GSPLIT_SOURCES["26"])
    elif exponent % 13 == 0:
        exclusions["gsplit"] = record("QSimple13Obstruction", GSPLIT_REASON["13"], GSPLIT_SOURCES["13"])
    elif exponent % 35 == 0:
        exclusions["gsplit"] = record(
            "QSimple35Obstruction",
            "A geometrically split abelian surface that is simple over ℚ has no rational point of order 35. The proof applies to every geometric splitting degree and requires simplicity over ℚ.",
            ["DNQuartic2025", "Clark2004", "ClarkXarles2008"])
    elif exponent % 30 == 0:
        exclusions["gsplit"] = record("QSimple30Obstruction", GSPLIT_REASON["30"], GSPLIT_SOURCES["30"])
    elif exponent % 63 == 0:
        exclusions["gsplit"] = record("QSimple63Obstruction", GSPLIT_REASON["63"], GSPLIT_SOURCES["63"])
    elif exponent % 45 == 0:
        exclusions["gsplit"] = record("QSimple45Obstruction", GSPLIT_REASON["45"], GSPLIT_SOURCES["45"])
    elif order % 7 == 0 and rank(2) >= 3:
        exclusions["gsplit"] = record("QSimple2214Obstruction", GSPLIT_REASON["2.2.14"], GSPLIT_SOURCES["2.2.14"])
    elif order % 5 == 0 and rank(2) >= 3:
        exclusions["gsplit"] = record("QSimple2210Obstruction", GSPLIT_REASON["2.2.10"], GSPLIT_SOURCES["2.2.10"])
    elif exponent % 5 == 0 and order % 8 == 0:
        exclusions["gsplit"] = record("QSimple40Obstruction", GSPLIT_REASON["40"], GSPLIT_SOURCES["40"])
    elif any(rank(p) >= 2 for p in range(5, exponent + 1) if all(p % q for q in range(2, p))):
        exclusions["gsplit"] = record("QSimpleRankTwoObstruction", GSPLIT_REASON["p.p"], GSPLIT_SOURCES["p.p"])
    elif exponent % 7 == 0 and order % 8 == 0:
        exclusions["gsplit"] = record(
            "QSimple228Obstruction",
            "A principally polarized abelian surface over ℚ that is simple over ℚ and geometrically split has rational 2-primary torsion of order at most four if it has a rational point of order 7. This group has 7-torsion and 2-primary order at least eight, so it is impossible in that class at every geometric splitting degree.",
            ["QSimple2214Obstruction", "QSimple63Obstruction", "Geometric2639Obstruction", "Faltings1983", "KenkuMomose1988", "GeometricLargePrimeSplitting"])
    elif exponent % 7 == 0 and order % 4 == 0:
        exclusions["gsplit"] = record("QSimple28Obstruction", GSPLIT_REASON["28"], GSPLIT_SOURCES["28"])
    elif rank(3) >= 2 and order % 8 == 0:
        exclusions["gsplit"] = record("QSimple612Obstruction", GSPLIT_REASON["6.12"], GSPLIT_SOURCES["6.12"])
    elif exponent % 3 == 0 and order % 32 == 0:
        exclusions["gsplit"] = record("QSimple96Obstruction", GSPLIT_REASON["2.48"], GSPLIT_SOURCES["2.48"])
    elif exponent % 11 == 0 and key not in {"11", "121"}:
        exclusions["gsplit"] = record(
            "Geometric11MixedObstruction",
            "A geometrically split abelian surface over ℚ with a rational point of order 11 has cyclic rational torsion of order 11 or 121.",
            ["Geometric22Obstruction", "Kamienny1992", "KenkuMomose1988", "QSimpleRankTwoObstruction"])
    elif key in GEOMETRIC_ORDER256_EXCLUSIONS:
        exclusions["gsplit"] = record("Geometric256Obstruction", GSPLIT_REASON["16.16"], GSPLIT_SOURCES["16.16"])
    elif exponent % 64 == 0 and key not in EXPONENT64_ALLOWED:
        exclusions["gsplit"] = record("GeometricExponent64Obstruction", GSPLIT_REASON["2.2.64"], GSPLIT_SOURCES["2.2.64"])
    # Preserve the older class-specific references where the proofs overlap.
    if key in GEOMETRIC_SEVEN_EXCLUSIONS:
        for cls in ("qsplit", "gsplit"):
            exclusions.setdefault(cls, record(
                "GeometricSevenExclusions",
                "The theorem on orders 80, 160 and 192 rules out this exact rational torsion group for every geometrically split genus-2 Jacobian.",
                ["Mazur1977", "QSimple40Obstruction", "QSimple96Obstruction"]))
    if rank(3) >= 2 and (remaining > 1 or exponent % 5 == 0 or exponent % 7 == 0):
        for cls in ("qsplit", "gsplit"):
            exclusions.setdefault(cls, record(
                "Geometric315Obstruction",
                "If a geometrically split genus-2 Jacobian has two independent rational points of order 3, its rational torsion order has no prime divisor other than 2 or 3.",
                ["Mazur1977", "QSimple612Obstruction", "QSimple45Obstruction", "Najman2010"]))
    # Keep earlier proofs for overlapping exclusions. The combined split side is
    # still open for [54], even though the simple-over-Q case is impossible.
    if ((order % 81 == 0 and key not in SPLIT_81_ORDER_ALLOWED) or
            (exponent % 27 == 0 and key not in SPLIT_27_POINT_ALLOWED)):
        reason = ("On a geometrically split genus-2 Jacobian, divisibility of the torsion order by 81 "
                  "forces the full group to be [81], [3,27] or [9,9]. A point of order 27 allows only "
                  "[27], [54], [108], [2,54], [3,27] or [81].")
        for cls in ("qsplit", "gsplit"):
            exclusions.setdefault(cls, record("GeometricPrimary3", reason, ["Mazur1977", "NajmanSextic2026", "BBDN2014"]))
    elif (exponent % 27 == 0 or order % 81 == 0) and key not in {"27", "81"}:
        exclusions.setdefault("gsplit", record(
            "GeometricPrimary3",
            "On a genus-2 Jacobian simple over ℚ and split over ℚ̄, a rational point of order 27 forces the full torsion group to be [27] or [81]. If 81 divides the torsion order, only [81] is possible.",
            ["NajmanSextic2026", "BBDN2014", "Kamienny1992", "KenkuMomose1988", "SerreTate1968"]))
    # Corollary 2 of the order-98 proof. Preserve earlier proofs for overlaps.
    if order % 49 == 0 and key not in {"49", "7.7"}:
        reason = ("A geometrically split genus-2 Jacobian whose rational torsion order is divisible "
                  "by 49 has full torsion [49] or [7,7]. In particular it has no rational point of order 98.")
        for cls in ("qsplit", "gsplit"):
            exclusions.setdefault(cls, record("Geometric98Obstruction", reason, ["QSimple28Obstruction"]))
    elif order % 7 == 0 and key not in {"7", "14", "21", "49"}:
        exclusions.setdefault("gsplit", record(
            "Geometric98Obstruction",
            "For a geometrically split genus-2 Jacobian simple over ℚ, a rational 7-point forces full torsion [7], [14], [21] or [49].",
            ["QSimple28Obstruction"]))
    # Invariant factors are in divisibility order. Preserve existing proofs.
    if rank(8) >= 2 or (rank(2) >= 4 and rank(4) >= 2 and exponent % 16 == 0):
        exclusions.setdefault("gsplit", record(
            "QSimple88Obstruction",
            "A geometrically split principally polarized abelian surface over ℚ with rational torsion containing [8,8] or [2,2,4,16] splits over ℚ. Neither subgroup can occur when the surface is simple over ℚ.",
            ["Geometric256Obstruction", "Najman2010", "SerreTate1968"]))
    # A subgroup [4,32] forces one specific full group in this class.
    if rank(4) >= 2 and exponent % 32 == 0 and key != "2.4.32":
        exclusions.setdefault("gsplit", record(
            "QSimple432Obstruction",
            "For a Jacobian simple over ℚ and split over ℚ̄, a rational subgroup [4,32] forces the full rational torsion group to be [2,4,32].",
            ["GeometricExponent64Obstruction", "GeometricPrimary3", "QSimple88Obstruction", "BruinNajman2017"]))
    return exclusions


def first_source(keys):
    """The earliest-dated source among the keys (as credited in the paper's tables), or None."""
    ks = [k for k in keys if k in SOURCES]
    return min(ks, key=lambda k: SOURCES[k]["year"]) if ks else None


# Credit text of a curve whose discoverer is given by citation keys: the short form of each source,
# except that the two databases are named as databases.  import_paper.py writes it as discovery.by;
# build.py compares it with a curve's discovery.by to tell whether the sources date only the group.
DISCOVERER_TEXT = {"BSSVY": "LMFDB genus 2 database (BSSVY 2016)",
                   "BookerSutherland": "Booker–Sutherland (extended database)"}


def credit_text(keys):
    return "; ".join(DISCOVERER_TEXT.get(k, SOURCES[k]["short"]) for k in keys if k in SOURCES)


# citation keys as they appear in the Source(s) column of table1.txt / table2.txt -> SOURCES keys
CITE_KEYS = {k: k for k in SOURCES}
CITE_KEYS["new"] = "BNSS2026"


def parse_source_column(s: str) -> tuple[list[str], bool]:
    """'\\cite{BookerSutherland}, new' -> (['BookerSutherland', 'BNSS2026'], rm_flag)."""
    import re
    rm = "RM" in s
    keys = []
    for m in re.finditer(r"\\cite\{([^}]*)\}", s):
        for k in m.group(1).split(","):
            k = k.strip()
            if k:
                keys.append(CITE_KEYS.get(k, k))
    rest = re.sub(r"\\cite\{[^}]*\}", "", s)
    rest = re.sub(r"\$\^\{?\\?(text|rm)?\{?RM\}?\}?\$", "", rest)
    if "new" in rest:
        keys.append("BNSS2026")
    out = []
    for k in keys:
        if k not in out:
            out.append(k)
    return out, rm


# --------------------------------------------------------------------------- infinitely many?

RECORD = "Najman2026"

# simple side: certified 'exact' families (census_infinity_record.md, sections 2 and 3)
_SIMPLE_EXACT = {
    "1": ("y² = x⁵ + x + t: every 3- and 17-integral t ≡ 3 (mod 51) has #J(𝔽₃) = 12 and #J(𝔽₁₇) = 205 (gcd 1), strict at 17 (family_1_certificate.log); the fibers t = 3, 4, 5, 7, 8 have trivial torsion, strict primes 7, 7, 7, 13, 13 and distinct G2-invariants (trivial_torsion_family.log)", ["ThisSite"]),
    "2": ("y² = x(x⁴ + x + t): the class [(0,0) − ∞] is a rational 2-torsion point for every t (checked over ℚ(t)). Every 3- and 5-integral t ≡ 2 (mod 15) has the reductions of t = 2 at 3 and 5: #J(𝔽₃) = 22 and #J(𝔽₅) = 20 (gcd 2), strict at 3 and 5, so its torsion is exactly [2] and its Jacobian is geometrically simple (family_2_certificate.log). The record's family y² = x(x⁵ + x + t) has no rational 2-torsion generically (x⁵ + x + t is irreducible over ℚ(t)); its fiber t = 2 is exact [2] only by an accidental extra root — found by the audit of 2026-09-18", ["ThisSite", "Audit2026"]),
    "2.2": ("y² = x(x−1)(x−2)(x³ + x + t): [x(x−1), 0] and [x(x−2), 0] mark [2,2] over ℚ(t). Every t ≡ 3 (mod 119) has #J(𝔽₇) = 72 and #J(𝔽₁₇) = 316 (gcd 4), strict at 17 (family_2_2_certificate.log)", [RECORD, "ThisSite"]),
    "2.2.2": ("y² = x(x−1)(x−2)(x² + x + t): [x, 0], [x−1, 0], [x−2, 0] mark [2,2,2] over ℚ(t). Every t ≡ 3 (mod 581) has #J(𝔽₇) = 32 and #J(𝔽₈₃) = 6824 (gcd 8), strict at 83 (family_2_2_2_certificate.log)", [RECORD, "ThisSite"]),
    "2.2.2.2": ("y² = x(x−1)(x−2)(x−3)(x−t): J[2] ≅ [2,2,2,2] is rational over ℚ(t). Every t ≡ 5 (mod 77) has #J(𝔽₇) = 48 and #J(𝔽₁₁) = 80 (gcd 16), strict at 11 (family_2222_certificate.log)", [RECORD, "ThisSite"]),
    "3": ("y² = (x³+x+1)² − t(x²+1)³ (contact form f = h² − λQ³): D = [x² + 1, 1] has order 3 over ℚ(t). Every 3-integral t ≡ 2 (mod 3) has #J(𝔽₃) = 3, strict (family_3_certificate.log)", [RECORD, "ThisSite"]),
    "10": ("contact-5 chart at b = 1: y² = (1 + tx + x²)² − (t+2)²x⁵, with [x, 1] = [(0,1) − ∞] of order 5 and [x − 1, 0] of order 2 over ℚ(t). Every t ≡ 15 (mod 35) has #J(𝔽₅) = 20 and #J(𝔽₇) = 30 (gcd 10), strict at 5 and 7 (family_10_certificate.log)", [RECORD, "ThisSite"]),
    "8": ("the A(8) chart, slice p = 2, r = 3 with free parameter t: a class D₈ of order 8 over ℚ(t). Every t ≡ 3 (mod 95) has #J(𝔽₅) = 16 and #J(𝔽₁₉) = 584 (gcd 8), strict at 19 (family_8_certificate.log); the class contains the record's fiber t = 3", [RECORD, "ThisSite"]),
    "4": ("y² = x·Q₄(x), Q₄ the norm from ℚ(√2) of the automatic-halving quadratic q_{α,β}, α = 1 + s√2, β = 1: Q₄ = u² + xl² with u = x² + x + 1 − 2s², l = 2x + 2, so D = [u, xl mod u] has 2D = [x, 0] ≠ 0 and order 4 over ℚ(s). Every s ≡ 1 (mod 57) has #J(𝔽₃) = 4 and #J(𝔽₁₉) = 412, strict at 19 (family_4_certificate.log)", [RECORD, "ThisSite"]),
    "2.4": ("y² = x(x² + (2t+1)x + t²)(x² + 3x + 1): D = [x² + tx + t, x(2x + t + 1) mod u] has 2D = [x, 0] ≠ 0, and with T = [x² + 3x + 1, 0] it marks [2,4] over ℚ(t). Every t ≡ 3 (mod 119) has #J(𝔽₇) = 56 and #J(𝔽₁₇) = 368 (gcd 8), strict at 17 (family_2_4_certificate.log)", [RECORD, "ThisSite"]),
    "2.2.4": ("y² = x(x+4)(x+9)(x² + (2t+1)x + t²): D = [x² + (t−1)x − 6t, x(4x + 5t + 6) mod u] has 2D = [x, 0] ≠ 0, and with [x+4, 0], [x+9, 0] it marks [2,2,4] over ℚ(t). Every t ≡ 1 (mod 91) has #J(𝔽₇) = 32 and #J(𝔽₁₃) = 208 (gcd 16), strict at 13 (family_224_certificate.log)", [RECORD, "ThisSite"]),
    "2.2.2.4": ("y² = x(x+1)(x+4)(x+9)(x+t²) (the square-branch chart of BNSS2026, Lemma 2.3): a half D₀ of [x, 0] and the classes [x+1, 0], [x+4, 0], [x+9, 0] mark [2,2,2,4] over ℚ(t). Every t ≡ 5 (mod 649) has #J(𝔽₁₁) = 128 and #J(𝔽₅₉) = 4000 (gcd 32), strict at 59 (family_2224_certificate.log)", [RECORD, "ThisSite", "BNSS2026"]),
    "2.2.4.4": ("the rational curve in A(2,2,4,4) of BNSS2026, Proposition 4.4, on y² = x(x+a²)(x+b²)(x+c²)(x+d²): a half D₀ of [x, 0], a half D₁ of [(x+a²)(x+b²), 0], [x+a², 0] and [x+c², 0] mark [2,2,4,4] over ℚ(s). Every s ≡ 3 (mod 1591) has #J(𝔽₃₇) = 1216 and #J(𝔽₄₃) = 1856 (gcd 64), strict at 37 (family_2244_certificate.log)", [RECORD, "ThisSite", "BNSS2026"]),
    "2.2.2.8": ("the rational curve on the K3 surface M(2,2,2,8) of BNSS2026, Theorem 4.7: (a,b,c,d) = (4t²(t+1)/(t²+t+1)², t/(t+1), −1, −t) on y² = x(x+a²)(x+b²)(x+c²)(x+d²). A rational point P has 4[P − ∞] = [x, 0] ≠ 0 and 8[P − ∞] = 0, and with three classes of order 2 it marks [2,2,2,8] over ℚ(t). Every t ≡ 2 (mod 403) has #J(𝔽₁₃) = 256 and #J(𝔽₃₁) = 1088 (gcd 64), strict at 31 (family_2228_certificate.log)", [RECORD, "ThisSite", "BNSS2026"]),
    "2.2.2.6": ("the M(2,2,2,6) chart: y² = x(x+2s²−sn)(x+2s²+sm−2sn−mn)(x+2s²+sm−sn−mn)(2x−mn)(2x+4s²−4sn−mn), on the line s = 7, m = 2: a class of order 6 and the rational J[2] mark [2,2,2,6] over ℚ(n). Every n ≡ 278 (mod 299) has #J(𝔽₁₃) = 240 and #J(𝔽₂₃) = 432 (gcd 48), strict at 23 (family_2226_certificate.log)", [RECORD, "ThisSite"]),
    "4.4": ("the Richelot quotient of the [2,2,4,4] family by the kernel K = {[(−c²,0) − ∞], [(0,0) − (−b²,0)], [(−a²,0) − (−d²,0)]}, the record's 'partner #5' (the certificate checks s = 5): the pushforwards of the two classes of order 4 mark [4,4] over ℚ(s). Since #J′(𝔽_p) = #J(𝔽_p) is always divisible by 64, group structures are used: every s ≡ 5 (mod 99061) has J′(𝔽₂₃) ≅ [8,64], J′(𝔽₅₉) ≅ [2,2,4,252] and J′(𝔽₇₃) ≅ [8,568]; the only abelian 2-group containing [4,4] that embeds in all three is [4,4], and the odd parts have gcd 1, so J′(ℚ)_tors is exactly [4,4]; strict at 73 (family_44_certificate.log)", [RECORD, "ThisSite"]),
    "2.8": ("the Richelot quotient of the [2,2,2,8] family by the kernel K = {[(−b²,0) − ∞], [(0,0) − (−a²,0)], [(−1,0) − (−t²,0)]}, the record's 'partner #4' at t = 2: the pushforward of the class of order 8 and a class of order 2 mark [2,8] over ℚ(t). Every t ≡ 2 (mod 82739) has J′(𝔽₁₇) ≅ [16,16], J′(𝔽₃₁) ≅ [2,2,272] and J′(𝔽₁₅₇) ≅ [4,24,264]; the only abelian 2-group containing [2,8] that embeds in all three is [2,8], and the odd parts have gcd 1, so J′(ℚ)_tors is exactly [2,8]; strict at 31 (family_2_8_certificate.log). The record's 'partner #4' is not one family: Magma orders the Richelot partners by the size of the roots, and partner #4 is K at t = 2, 3 but {[(−a²,0) − ∞], [(0,0) − (−b²,0)], [(−1,0) − (−t²,0)]} at t = 5, 7 (audit of 2026-10-18)", [RECORD, "ThisSite"]),
    "2.10": ("Elkies' 5-torsion chart with three rational Weierstrass points, slice (t, 2, 3): D₅ = [Q, x] has order 5 and two root-pair classes generate (ℤ/2)², so [2,10] is marked over ℚ(t). Every t ≡ 31 (mod 85) has #J(𝔽₅) = 40 and #J(𝔽₁₇) = 260 (gcd 20), strict at 17 (family_210_certificate.log)", [RECORD, "ThisSite", "Elkies2024"]),
    "2.2.10": ("Elkies' 5-torsion chart with four rational Weierstrass points on the nodal cubic a³ + 5a² − (5/9)ab² + (1/3)b² = 0, parametrised by τ: D₅ = [Q, x] has order 5 and the root-pair classes generate (ℤ/2)³, so [2,2,10] is marked over ℚ(τ). Every τ ≡ 57 (mod 65) has #J(𝔽₅) = 40 and #J(𝔽₁₃) = 120 (gcd 40), strict at 13 (family_2210_certificate.log)", [RECORD, "ThisSite", "Elkies2024"]),
    "7": ("contact-7 chart h = 1 − (7/2)x + ax² + bx³, f = (h² + (x−1)⁷)/x², slice a = t, b = 1: [(1, h(1)) − ∞] has order 7 over ℚ(t). Every 3-integral t ≡ 2 (mod 3) has #J(𝔽₃) = 7, strict (family_7_certificate.log)", [RECORD, "ThisSite"]),
    "9": ("contact-9 chart h = 1 − (9/2)x + (63/8)x² − (105/16)x³ + tx⁴, f = (h² + (x−1)⁹)/x⁴: [(1, h(1)) − ∞] has order 9 over ℚ(t). Every 3-integral t ≡ 1 (mod 3) has #J(𝔽₃) = 9, strict (family_9_certificate.log)", [RECORD, "ThisSite"]),
    "11": ("Flynn's family y² = x⁶ + 2x⁵ + (2t+3)x⁴ + 2x³ + (t²+1)x² + 2t(1−t)x + t² (as quoted by Daowsud–Schmidt): [∞₋ − ∞₊] has order 11 over ℚ(t). Every t ≡ 11 (mod 15) has #J(𝔽₃) = 11 and #J(𝔽₅) = 22, strict at 5 (family_11_certificate.log). The record also cites the Daowsud–Schmidt continued-fraction family, not certified here", [RECORD, "ThisSite", "DaowsudSchmidt"]),
    "6": ("the contact-6 family h = t + x + x² + x³, y² = h² − (x−1)⁶: [(1, h(1)) − ∞] has order 6 over ℚ(t). Every t ≡ 16 (mod 33) has #J(𝔽₃) = 12 and #J(𝔽₁₁) = 102 (gcd 6), strict at 11 (family_6_certificate.log). The record's family, the plain M(12) chart T₁₂ = ax² − x + r, h = (x−r)(T₁₂+1), f = ax²T₁₂(T₁₂+1), has torsion exactly [6] generically, but its class of order 2 is divisible by 2 in J(𝔽_p) in every good residue class tested, so it has no explicit residue-class certificate (audit of 2026-10-18)", ["ThisSite", RECORD]),
    "12": ("the rational-Weierstrass subchart a = (1−z²)/(4(r+1)) of the M(12) chart, slice r = 3: T₁₂ + 1 has the rational root w = 8/(1−z), and [P − (w, 0)] has order 12 over ℚ(z). Every z ≡ 37 (mod 77) has #J(𝔽₇) = 60 and #J(𝔽₁₁) = 168 (gcd 12), strict at 11 (family_12_certificate.log)", [RECORD, "ThisSite"]),
    "2.12": ("the line a = (1−r)/4 in the M(12) chart: [P − (2, 0)] has order 12, and the root u = −2r/(r−2) gives a class [(x−u)(x−2), 0] of order 2 outside it, so [2,12] is marked over ℚ(r). Every r ≡ 2 (mod 35), r ≠ 2, has #J(𝔽₅) = 24 and #J(𝔽₇) = 48 (gcd 24), strict at 7 (family_2_12_certificate.log)", [RECORD, "ThisSite"]),
    "2.6": ("contact-6 chart f = h² − (x−1)⁶ with h = 1 + tx + x² + x³ (h(0) = 1 gives the root x = 0): D₆ = [(1, h(1)) − ∞] has order 6 and [x, 0] is a class of order 2 outside ⟨D₆⟩, so [2,6] is marked over ℚ(t). Every t ≡ 13 (mod 39) has #J(𝔽₃) = 12 and #J(𝔽₁₃) = 120 (gcd 12), strict at 13 (family_2_6_certificate.log). The record's 'h cubic' needs h(0) = 1 for the class of order 2", [RECORD, "ThisSite"]),
    "14": ("rational-root subfamily of the contact-7 chart: r = 1 − s², h(r) = s⁷, slice b = 1. [(1, h(1)) − ∞] has order 7 and [(r, 0) − ∞] order 2 over ℚ(s). Every s ≡ 31 (mod 35) has #J(𝔽₅) = 28 and #J(𝔽₇) = 70 (gcd 14), strict at 7 (family_14_certificate.log)", [RECORD, "ThisSite"]),
    "18": ("rational-root subfamily of the contact-9 chart: r = 1 − s², h(r) = s⁹. [(1, h(1)) − ∞] has order 9 and [(r, 0) − ∞] order 2 over ℚ(s). Every s ≡ 23 (mod 91) has #J(𝔽₇) = 72 and #J(𝔽₁₃) = 198 (gcd 18), strict at 13 (family_18_certificate.log)", [RECORD, "ThisSite"]),
    "5": ("the contact-5 family y² = (1 + x + x²)² − tx⁵: [x, 1] = [(0,1) − ∞] has order 5 over ℚ(t). Every 3-integral t ≡ 1 (mod 3) has #J(𝔽₃) = 5, strict (family_5_certificate.log). The record names no family for [5]; the normalized five-torsion chart f = h² − (1+a+b)²x⁵, h = 1 + ax + bx², of the lab inventory it refers to has f(1) = 0 for all a, b, so its torsion contains [10] (audit of 2026-10-18)", ["ThisSite", RECORD]),
    "20": ("the halving component b = (a²−1)/2 of the contact-5 chart: h = 1 + tx + ((t²−1)/2)x², f_t = h² − ((t+1)⁴/4)x⁵. Over ℚ(t), D₅ = [x, 1] has order 5 and H = [x² + 2x/(t+1), (t+2)x + 1] has order 4 (2H = [x − 1, 0]), so ℤ/20 is marked. Every t ≡ 1 (mod 21) has #J(𝔽₃) = 20 and #J(𝔽₇) = 40 (gcd 20), strict at 7 (family_20_certificate.log)", [RECORD, "ThisSite"]),
    "2.20": ("the extra-2 locus t = −(z⁴ + 4z + 4)/(z⁴ + 4z³ + 8z² + 8z + 4) of the [20] family, where f_t has the second rational root z/(t+1): [x − z/(t+1), 0] is a class of order 2 outside ⟨D₅, H⟩, so [2,20] is marked over ℚ(z). Every 7-integral z ≡ 1 (mod 7) has #J(𝔽₇) = 40, strict (family_220_certificate.log)", [RECORD, "ThisSite"]),
    "21": ("Leprévost's 1991 one-parameter degree-5 family f₂₁ = A₂₁² − k₂₁x³(x−1)²: D = [x, A₂₁(0)] has order 21 over ℚ(t). Every 5-integral t ≡ 1 (mod 5) has #J(𝔽₅) = 21, strict (family_21_certificate.log)", [RECORD, "ThisSite", "Leprevost1991"]),
    "22": ("Flynn's order-11 family on the curve t = (−s²(s²+1)(s⁴−s²+1) + 2s⁵)/(s²−1)², where x = s² is a root: over ℚ(s), [∞₁ − ∞₂] has order 11 and [(s², 0) − ∞₁] has order 22. Every 5-integral s ≡ 2 (mod 5) has #J(𝔽₅) = 22, strict (family_22_certificate.log)", [RECORD, "ThisSite"]),
    "23": ("the Kuru–Sadek quadratic-order construction, genus-2 specialization f_t = A² − λx⁴(x−1), with β = (t²+1)²/(4t²), s = (t²−1)/(2t), α = β − s⁵/β^{3/2}, λ = (α−1)⁴/((α−β)²α): D = [x, A(0)] has order 23 over ℚ(t). Every t ≡ 17 (mod 91) has #J(𝔽₇) = 46 and #J(𝔽₁₃) = 115 (gcd 23), strict at 7 and 13 (family_23_certificate.log)", [RECORD, "ThisSite", "KuruSadek"]),
    "30": ("the simultaneous contact-5 / contact-6 family f = h₆² − (x−1)⁶ = h₅² − Kx⁵ over ℚ(R), branch −1: D₅ = [x, h₅(0)] has order 5 and D₆ = [x − 1, h₆(1)] has order 6. Every R ≡ 110 (mod 143) has #J(𝔽₁₁) = 150 and #J(𝔽₁₃) = 120 (gcd 30), strict at 13 (family_30_certificate.log)", [RECORD, "ThisSite"]),
    "32": ("the reconstructed Elkies order-32 component, parametrized as y² = h² − a²x⁵(x+1), h = ax³ + bx² + cx + 1, a = −2w³(w⁴ − w³ + 2w² − w + 1), r = 1/(w⁴ − 1) (b, c in the certificate): over ℚ(w), D = [x, 1] has 16D = [x − r, 0] ≠ 0 and 32D = 0. The member w = 2 is Elkies' printed curve. Every w ≡ 16 (mod 91) has #J(𝔽₇) = 64 and #J(𝔽₁₃) = 160 (gcd 32), strict at 7 (family_32_certificate.log)", [RECORD, "ThisSite", "Elkies2002"]),
    "3.3": ("Bruin–Flynn–Testa 2014, Theorem 6, on the line r = 2, s = 3: F = G₁² + 12H₁³ = G₂² + 12tH₂³ with H₁ = x² + 2x + t, H₂ = x² + x + 2; T₁ = [H₁, G₁] and T₂ = [H₂, G₂] have order 3 and T₂ ∉ ⟨T₁⟩, so (ℤ/3)² is marked over ℚ(t). Every t ≡ 19 (mod 65) has #J(𝔽₅) = 9 and #J(𝔽₁₃) = 198, strict at 13 (family_33_certificate.log)", [RECORD, "ThisSite", "BFT2014"]),
    "2.2.2.10": ("Elkies' Clebsch–Klein family y² = x∏(x − rᵢ²), Σrᵢ = Σrᵢ³ = 0, on the tangent section of the Clebsch surface at P₀ = (1, −8, −7, 5, 9): r(u) = (Σvᵢ³)P₀ − 3(ΣP₀ᵢvᵢ²)v with v = (7, 56u, 0, −10 − 17u, 3 − 39u). [∞₊ − ∞₋] has order 5 and J[2] is rational, so [2,2,2,10] is marked over ℚ(u). Every 11-integral u ≡ 7 (mod 11) has #J(𝔽₁₁) = 80, strict (family_22210_certificate.log)", [RECORD, "ThisSite", "Elkies2024"]),
    "3.12": ("the line (A,B) = (−2/3, −10) of the order-12 chart A(12) in coordinates (A,z,B) = (p², z, pr): the curves C_z have a rational class of order 12, and over the function field of E: w² = (3z²+25)(3z²+121) (conductor 990, rank 1, P = (−15, 30) on the minimal model) a second, independent rational 3-torsion class. For R = 110m·P the curve C_{z(R)} has the same reduction as 3.12.b (z = 5) at 37 and 41, so its torsion divides gcd(#J(𝔽₃₇), #J(𝔽₄₁)) = gcd(1332, 1980) = 36 = #[3,12], and its Frobenius at 37 is strict; the G2-invariants at z = 5 and z = 13/21 differ (family_312_certificate.log)", ["ThisSite"]),
    "19": ("the rational one-parameter family F1: y² = f_r, λ = −r⁴/(r−1)³, S = (λ(x−1)³ + x⁴)/(x−r), A = (S − x(x−1)(x−r))/2, f_r = A² + λx(x−1)⁴ = B² − x⁵(x−1) with B = A + x(x−1)(x−r); P₀ = (0, A(0)), P₁ = (1, A(1)) satisfy P₀ + 4P₁ ~ 5∞ and 5P₀ + P₁ ~ 6∞ (determinant −19), so [P₀ − ∞] has order 19 over ℚ(r). Census curve 19.a is the fiber r = −1. For every 3-integral r ≡ 2 (mod 3) the curve has the same good reduction at 3 as r = 2, with #J(𝔽₃) = 19 and a strict Frobenius, so its torsion is exactly [19] and its Jacobian is geometrically simple; the G2-invariants at r = 2 and r = 5 differ (family_19_certificate.log). Leprévost (1991) gave a family with a class of order 19; whether it is this one was not checked", ["ThisSite", "Leprevost1991"]),
    "13": ("relation-lattice family: B − A = x(x−1)², B + A = (x−1)³ + tx², f_t = A² + tx³(x−1)² = B² − x(x−1)⁵; [P₁ − ∞] has order 13 over ℚ(t) (lattice (3,2),(1,5)). Every 3-integral t ≡ 1 (mod 3) has the reduction of t = 1 at 3: #J(𝔽₃) = 13, strict (family_13_certificate.log)", ["ThisSite"]),
    "15": ("relation-lattice family: B − A = tx² + (x−1)³, B + A = x³, f_t = A² + tx⁵ = B² − x³(x−1)³; a class of order 15 over ℚ(t) (lattice (5,0),(−3,3)). Every 3-integral t ≡ 1 (mod 3) has #J(𝔽₃) = 15, strict (family_15_certificate.log). (The record's [15] was only inherited from [30], i.e. containment)", ["ThisSite"]),
    "16": ("relation-lattice family: λ = −(t−1)²/t, B − A = (x−1)²(x−t), B + A = x²·(λx + (x−1)²)/(x−t), f_t = A² + λx³(x−1)² = B² − x²(x−1)⁴; a cyclic class of order 16 over ℚ(t) (lattice (3,2),(−2,4)). Every 3-integral t ≡ 2 (mod 3) has #J(𝔽₃) = 16, strict (family_16_certificate.log)", ["ThisSite"]),
    "17": ("relation-lattice family: λ = −(t−1)³/t², B − A = (x−1)²(x−t), B + A = x·((x−1)³ + λx²)/(x−t), f_t = A² + λx³(x−1)² = B² − x(x−1)⁵; a class of order 17 over ℚ(t) (lattice (3,2),(−1,5)). Every 3-integral t ≡ 2 (mod 3) has #J(𝔽₃) = 17, strict (family_17_certificate.log)", ["ThisSite"]),
    "24": ("relation-lattice family with lattice (4,1),(0,6): f = A² + λx⁴(x−1) = B² − (x−1)⁶, B − A = (x−1)g₁, B + A = g₂, g₁g₂ = λx⁴ + (x−1)⁵, over the rational curve of quadratics g₁ = x² − e₁x + e₂, e₁ = (−33t⁴+65t³−42t²+11t−1)/t⁴, e₂ = (−9t³+15t²−7t+1)/t³. Every t ≡ 9 (mod 35) has #J(𝔽₅) = 24 and #J(𝔽₇) = 48, strict at 7 (family_24_certificate.log)", ["ThisSite"]),
    "25": ("relation-lattice family with lattice (5,0),(1,5): f = A² + λx⁵ = B² − x(x−1)⁵, B − A = xg₁, B + A = g₂, over the same rational curve of quadratics g₁ as for [24]. Every t ≡ 3 (mod 77) has #J(𝔽₇) = 50 and #J(𝔽₁₁) = 75, strict at 11 (family_25_certificate.log)", ["ThisSite"]),
    "26": ("the rational curve s = (16/3)(1+3t)⁴/d(t), d(t) = 1 + 28t + 312t² + 1728t³ + 4752t⁴ + 5184t⁵, on the [13] family, where f_s has the rational root x₀ = −(1/3)(1+6t)⁶/d(t): Z/26 is marked over ℚ(t). Every t ≡ 17 (mod 35) has #J(𝔽₅) = 26 and #J(𝔽₇) = 78, strict at 7 (family_26_certificate.log)", ["ThisSite"]),
    "2.16": ("the [16] family at s = 3/4 + u², where f has two rational roots: [2,16] is marked over ℚ(u). Every 5-integral u ≡ 1 (mod 5) has #J(𝔽₅) = 32, strict (family_216_certificate.log)", ["ThisSite"]),
    "2.14": ("the contact-7 two-root surface (h = 1 − (7/2)x + ax² + bx³, f = (h² + (x−1)⁷)/x², with roots 1 − s², 1 − t²), slice s = 1: [2,14] is marked over ℚ(t). Every t ≡ 2 (mod 65) has #J(𝔽₅) = 28, and a strict Frobenius at 13 (family_214_certificate.log)", ["ThisSite"]),
    "2.2.8": ("the odd M₁(8,2,2) family of the lab inventory, f = ((1−u)x+1)((1−v)x+1)((u+v+2)x+1)(−x² + (u²v−u²+uv²−u−v²−v−2)x − (u²+uv+v²+u+v+1)), Q = (−1, uv(u+v+1)), slice v = 3: [2,2,8] is marked over ℚ(u). Every u ≡ 11 (mod 371) has #J(𝔽₇) = 64 and #J(𝔽₅₃) = 3296, gcd 32, strict at 53 (family_228_certificate.log)", ["ThisSite"]),
    "2.2.14": ("the contact-7 chart with three rational roots 1 − s₁², 1 − u², 1 − s₃²: at s₁ = −1/2 the pairs (u, s₃) form a genus-1 curve birational to E: y² = x³ − 12x (rank 1, P = (−2, 4)), and [2,2,14] is marked over its function field. For R = (1 + 26k)P (26 = lcm of the orders of P mod 17 and mod 29) the curve has the reduction of R = P, (u, s₃) = (−13/49, 13/50), at 17 and 29: #J(𝔽₁₇) = 392, #J(𝔽₂₉) = 1120, gcd 56, strict at 17 (family_2214_certificate.log)", ["ThisSite"]),
    "2.4.4": ("Nicholls' family Λ₃₃₄ (as built in the Genus2TorsionNotebook), on its rational locus where l₃ = x² − a splits (a = w², w = (m²t² − t⁴ + t²)/((m² + t² − 1)t), s = m(w − t)), slice t = m = 2 with parameter v: two order-4 classes from halving identities F = cu² + Rl² for R = l₃ and R = l₂, so [2,4,4] is marked over ℚ(v). Every v ≡ 2 (mod 589) has the reductions of v = 2 at 19 and 31: #J(𝔽₁₉) = 288, #J(𝔽₃₁) = 1088, gcd 32 = #[2,4,4], strict at 31 (family_244_certificate.log)", ["ThisSite", "Nicholls2018", "Genus2TorsionNotebook"]),
    "2.2.2.12": ("BNSS2026, Theorems 3.1 and 3.3 give the family C_P, P = ψ(nQ) on the surface a²+b²+c² = u²+v², a⁴+b⁴+c⁴ = u⁴+v⁴, with E: y² = x³ − 21x − 20 of rank 1 and ψ(2Q) = P₁ = [120:143:266:218:241]. For n ≡ 2 (mod 560) the curves C_{ψ(nQ)} have the same reduction as C_{P₁} at 29, 37 and 71, so their torsion divides gcd(#J(𝔽₂₉), #J(𝔽₃₇)) = 96 = #[2,2,2,12] and their Frobenius at 71 is strict; the G2-invariants at ψ(2Q), ψ(4Q) differ (family_22212_certificate.log; argument from the audit of 2026-09-18). Since 2026-10-18 the certificate also checks the inputs from BNSS2026 over the function field of E: ψ(E) lies on the surface, and explicit classes generate [2,2,2,12] in J(ℚ(E))", ["ThisSite", "Audit2026", "BNSS2026", "Choudhry"]),
    "3.6": ("Bruin–Flynn–Testa's (ℤ/3)² family (BFT 2014, Theorem 6) on the rational curve (r, s, t) = (1 − 3l², −1/(9l²(l−1)²), (3l² − 3l + 1)²), where F = G₁² + 4sH₁³ is a quintic with the rational root x₀ = 2l − 1: T₁ = [H₁, G₁] and T₂ = [H₂, G₂] (order 3, independent) and [x − x₀, 0] (order 2) mark [3,6] over ℚ(l). Every l ≡ 2 (mod 407) has #J(𝔽₁₁) = 126 and #J(𝔽₃₇) = 1746 (gcd 18), strict at 37 (family_3_6_certificate.log)", ["ThisSite", "BFT2014"]),
    "2.2.6": ("y² = F₁F₂ with F₁ = x(x² − (t+3)x + 3t + 2), F₂ = (x−1)(x−2)(x−t): F₁ − F₂ = 2t is constant, so D₃ = ∞₊ − ∞₋ has order 3, and the four rational roots give rational 2-rank 3: [2,2,6] is marked over ℚ(t). Every t ≡ −2 (mod 145) has #J(𝔽₅) = 24 and #J(𝔽₂₉) = 648, strict at 29 (family_2_2_6_certificate.log); t = −2 is the census curve 2.2.6.a", ["ThisSite"]),
    "2.2.12": ("y² = x(x² − Sx + w²)(x − a²)(x − b²)(x − c²) with S = a² + b² + c², w² = a²b² + a²c² + b²c² (as in BNSS2026, F₁ − F₂ = (abc)², so D₃ = ∞₊ − ∞₋ has order 3), on the conic a = m² − 1, b = 2m + 1, c = 2(m² + m + 1), w = −(2a² + ab + 2b²): since S + 2w = (a + b)² is a square, the class [x² − Sx + w², 0] of the irrational root pair has an explicit half D₄ over ℚ(m), and with [x(x − a²), 0], [x(x − b²), 0] it marks [2,2,12]. Every m ≡ 3 (mod 1357) has #J(𝔽₂₃) = 528 and #J(𝔽₅₉) = 3984 (gcd 48), strict at 59 (family_2_2_12_certificate.log). A second family, over the rank-1 elliptic curve A² = τ⁴ + τ³ − 17τ² + 7τ + 49 (Jacobian of conductor 2660), contains the census curve 2.2.12.a: for R = 36k·P it has the reductions of 2.2.12.a at 17 and 233, #J = 240 and 56496 (gcd 48), strict at 233 (family_2_2_12_control_certificate.log)", ["ThisSite", "BNSS2026"]),
    # simple [3,9] (2026-10-19, torsion_jac notes/simple39_2026_10_19.md)
    "3.9": ("the pencil C_t: y² = (t²x³ + 3(t + 1)x + 1)² + 32t²x³, a line of the [9]-chart of 2026-10-13, with the class [x² + (3x + 1)/t, (2t − 12)x − 4] of order 9 over ℚ(t). Since (4t + 1)f_t = B² + 4t²(tx² − x − 1)³ with B = t²x³ + 6t²x² + (9t + 3)x + 2t + 1, after the base change t = (s² − 1)/4 the class [x² − (x + 1)/t, 2s(2x + 1)] is a second rational point of order 3, not in the span of the first, so [3,9] is marked over ℚ(s). Every 7- and 17-integral s ≡ 5 (mod 119) has #J(𝔽₇) = 81 and #J(𝔽₁₇) = 351 (gcd 27), strict at 17 (family_3_9_certificate.log). The census curve 3.9.a is not on the pencil. Leprévost's family C_t (1995), whose Jacobians contain [3,9], is geometrically split for every rational t ≠ 0, 1: it has a degree-3 map onto an elliptic curve over ℚ(√−3) (leprevost_3_9_split.log)", ["ThisSite"]),
    # simple [4,8] and [2,4,8] (2026-10-19, torsion_jac notes/simple248_2026_10_19.md)
    "4.8": ("the M₁(8,2^w) odd model y² = xA(x)B(x) of the [4,8] tangent cover, restricted to the rational curve w = (13R − 12)/(12R − 13), R = 3(τ² − 4)/(2(τ² − 9)), on which both 2-descent conditions for halving T₀ = [x, 0] hold identically: P₈ = (−R, y₀) − ∞ (order 8) and the tangent half H of T₀ (order 4) mark [4,8] over ℚ(τ). Every 13- and 41-integral τ ≡ 4 (mod 533) has #J(𝔽₁₃) = 128 and #J(𝔽₄₁) = 1888 (gcd 32), strict at 41 (family_4_8_certificate.log)", ["ThisSite"]),
    "2.4.8": ("the M₁(8,2^w) odd model y² = xA(x)B(x) of the [4,8] tangent cover (A = x² + (R³ + 4R²t + R − 8Rt + 4t)x + R⁴, B = (R + 2 + 4t)x² + (R² + 4R + 1 + 8t)x + 2R² + R + 4t, t = (2R² + (1 − w²)R − 2w²)/(4(w² − 1))), in which P₈ = (−R, y₀) − ∞ has order 8, restricted to the line w = (13R − 12)/(12R − 13), R = 3(τ² − 4)/(2(τ² − 9)). There both 2-descent conditions for halving T₀ = [x, 0] hold identically, so the tangent half H (2H = T₀) is defined over ℚ(τ) and ⟨P₈, H⟩ = [4,8]. B splits over the genus-1 curve D: σ² = τ⁴ − 36τ² + 36, whose Jacobian y² = x³ − 36x (conductor 576) has rank 1, and [x − β, 0] for a root β of B completes [2,4,8] over ℚ(D). For R_k = R₀ + 60kP (R₀ over τ = 12/35, P from τ = −1), τ(R_k) ≡ 12/35 modulo 11 and 53, where J(𝔽₁₁) ≅ [2,4,16] and J(𝔽₅₃) ≅ [2,4,328] (#J = 128 and 2624, gcd 64), strict at 53, so J(ℚ)_tors is exactly [2,4,8]; the G2-invariants at R₀ and at 60P differ (family_2_4_8_certificate.log). The census curve 2.4.8.a, (R, w) = (−16/11, 14/11), where A splits instead of B, is not on D", ["ThisSite"]),
    "2.2.16": ("a quintic model y² = f(x) with Weierstrass point W at infinity and two relations, f = A² − x⁴(x − 1) with A(1) = 0 and f = A′² − x·q² with A′(0) = −A(0), so that Q = [P − W] (P = (0, A(0))) satisfies 4Q = [x − 1, 0] and the class H = [q, A′ mod q] satisfies 2H = Q: H has order 16. Curves with two further rational roots x₁ = ξ(s₁)², x₂ = ξ(s₂)² (ξ = (s² + 1)/(2s)) form an elliptic surface over the λ-line, λ = (1 − s₁s₂)/(s₁ + s₂), of Mordell–Weil rank at least 2; the section 2P gives a rational family on which [2,2,16] = ⟨H, [x − x₁, 0], [x − x₂, 0]⟩ is marked over ℚ(λ). Every 31- and 37-integral λ ≡ 415 (mod 1147) has J(𝔽₃₁) ≅ [2,2,272] and J(𝔽₃₇) ≅ [2,2,304] (#J = 1088 and 1216, gcd 64), strict at 31 and 37, so J(ℚ)_tors is exactly [2,2,16]; the G2-invariants of the members differ. The census curve 2.2.16.b is the member λ = 2 (family_2_2_16_certificate.log)", ["ThisSite"]),
    "6.6": ("Bruin–Flynn–Testa's (ℤ/3)² family (BFT 2014, Theorem 6) on the locus s = −4/(r − 2)², t = r²/4, where after scaling F = −q_r·b_r with q_r = 3x² + 6x + 4r − 1 and b_r = 8(r − 2)x³ + 3r(3r − 8)x² + 6r²(r − 3)x + r²(r² − 6r + 1): T₁ = [H₁, G₁] and T₂ = [H₂, G₂] have order 3 and [q_r/3, 0] has order 2. On the rational curve r = 4/(u³ + 3u + 2) the cubic b_r has the rational root (u² − 2u − 1)/(u(u³ + 3u + 2)), which gives a second rational 2-torsion class, so [6,6] is marked over ℚ(u). Every u = 1/2 + 259k with k ∈ ℤ has #J(𝔽₇) = 36, generated by the marked classes, and #J(𝔽₃₇) = 1044 with absolutely simple reduction at 37, so J(ℚ)_tors is exactly [6,6] and J is geometrically simple; the G2-invariants of the members differ. The census curve 6.6.a is the member u = 1/2 (family_6_6_certificate.log)", ["ThisSite", "BFT2014"]),
    "40": ("a relation-lattice family (in the sense of Leprévost and Elkies) on a quintic model with Weierstrass points W at infinity and E = (e, 0): f = A² + λx⁴(x − e) with A(e) = 0 and f = A′² + λ(x − 1)⁵, so that D₁ = [x, A(0)] satisfies 4D₁ = [x − e, 0] (order 8) and D₂ = [x − 1, A′(1)] has order 5; (x − 1)⁵ − x⁴(x − e) must split as 2 + 2, which happens on a rational curve with parameter k, so ℤ/40 = ⟨D₁ + D₂⟩ is marked over ℚ(k). Every 7- and 17-integral k ≡ −1 (mod 119) has #J(𝔽₇) = 40 and #J(𝔽₁₇) = 320 (gcd 40), strict at 17, so J(ℚ)_tors is exactly [40] and J is geometrically simple; the G2-invariants of the members differ. The census curve 40.a (Elkies 2002) is not in the family (family_40_certificate.log)", ["ThisSite"]),
    "2.18": ("the rational family y² = A² − λx³(x − 1)², where s = (k² + 3)/4, r = (k² + 3)/(k − 1)², λ = (s − 1)²/s³ and A = ((x − 1)² + λ(x³ − (x − 1)(x − r)(x − s)))/2. The principal-divisor relations 3D₀ + 2D₁ = 0 and 3D₁ + Tᵣ + Tₛ = 0 give a class D₀ of exact order 9 and independent rational Weierstrass classes Tᵣ,Tₛ of order 2. For every integer k ≡ 0 (mod 85), #J(𝔽₅) = 36 and #J(𝔽₁₇) = 324 bound the exact torsion by [2,18]; the Frobenius polynomial at 17 is X⁴ + X³ + 16X² + 17X + 289, and its root-ratio resultant proves absolute simplicity. The moduli vary. The member k = 0 is ℚ-isomorphic to census curve 2.18.a (family_2_18_simple_certificate.log)", ["Simple2182026"]),
    # simple [28] (2026-10-19, torsion_jac notes/pf28_2026_10_19.md)
    "28": ("Platonov–Fedorov 2018, formula (8): C_t: y² = a₅x⁵ + a₄x⁴ + a₃x³ + a₂x² + a₁x + (t + 1)⁴(t² + t + 1)², a₅ = −4t⁵(t + 1)(2t + 1)(t² + t + 1)² (a₄, …, a₁ as in (8) and in family_28_certificate.m), built from ω₁² − f = (x − 1)⁵x and ω₃² − ω₄²f = (x − 1)²x⁶, i.e. functions with divisors 5P + Q − 6∞ and 2P + 6Q − 8∞. Over ℚ(t) the class D = [x − 1, −t⁵(t + 1)] = P − ∞ has order 28 (14D = [x − (t + 1)²/(2t + 1), 0], Q − ∞ = −5D). Every 5- and 7-integral t ≡ 1 (mod 35) has #J(𝔽₅) = 28 and #J(𝔽₇) = 56 (gcd 28), strict at 7 (family_28_certificate.log). The census curves 28.a and 28.b are not on the family (28.b is a fiber only over ℚ(√−7))", ["PlatonovFedorov2018", "ThisSite"]),
}

# simple side: a family with J(Q)_tors ⊇ G is proven, but not exactness/simplicity of infinitely many members
_SIMPLE_FAMILY = {
}

# simple side: open, with a note from the record
_SIMPLE_OPEN_NOTES = {
    "31": "every known example has real multiplication (by ℤ[√2]); a single curve is known",
    "2.22": "two curves with real multiplication by ℤ[φ] (φ² = φ + 1) are known, and one without: A. Sutherland's curve y² + (x² + x)y = 9x⁶ + 111x⁵ + 279x⁴ − 485x³ − 282x² + 1836x + 1456 (conductor 30066300) has End(J_ℚ̄) = ℤ; its torsion and End(J_ℚ̄) = ℤ (the Frobenius fields at 13 and 19 are quartic CM fields with no common quadratic subfield) are checked in sutherland_2_22_check.log",
    "2.2.20": "the displayed curve is the unique one in its one-parameter family (BNSS2026, §'A second order-80 group', by Chabauty); Elkies' family gives infinitely many Jacobians of order 80, but with group [2,2,2,10]",
}

# split side: HLP 2000, Theorem 1 / Table 1 (families with J(Q)_tors ⊇ G; the Jacobians are
# isogenous to products of elliptic curves by construction)
_SPLIT_FAMILY = {
    "20": "ℙ²", "21": "ℙ²", "3.9": "ℙ²", "30": "ℙ²", "35": "positive rank elliptic curve",
    "6.6": "ℙ²", "3.12": "ℙ²", "40": "positive rank elliptic surface", "45": "positive rank elliptic curve",
    "2.24": "ℙ²", "5.10": "positive rank elliptic surface", "60": "positive rank elliptic curve",
    "8.8": "ℙ²", "2.4.8": "ℙ²", "6.12": "positive rank elliptic surface", "2.6.6": "positive rank elliptic surface",
    "2.2.24": "positive rank elliptic curve", "2.2.4.8": "positive rank elliptic surface",
}
_SPLIT_FAMILY_OTHER = {
    "48": ("Howe 2015, Theorem 3.2 and Remark 3.3: a family of genus-2 curves whose Jacobians have a rational point of order 48, parametrised by an elliptic curve of rank 2; the Jacobians are split over ℚ by the 2-gluing construction", ["Howe2015"]),
}
# split side: certified here (exact torsion for infinitely many members, Jacobians split by construction)
_SPLIT_EXACT = {
    "8.8": ("the conjugation self-gluing of the X₁(8) curve E_t at t = m²/(m² + 1) (Genus2TorsionNotebook): with N = m⁸ − 4m⁶ − 2m⁴ − 4m² + 1 and F(u) = −N(u + 1)(16m⁸(u + 1)² − N²u), C_m: y² = F(x²); (x, y) ↦ (x², y) and (x, y) ↦ (1/x², y/x³) map C_m onto E′: Y² = F(u) ≅ E_t, so J(C_m) is isogenous over ℚ to E′ × E′. [8,8] is marked over ℚ(m). Here #J(𝔽_p) = #E′(𝔽_p)² is always divisible by 256, so the group structure is used instead: every m ≡ 2 (mod 4381) has the reductions of m = 2 at 13 and 337, with J(𝔽₁₃) = (ℤ/16)² (no odd part, 2-rank 2) and J(𝔽₃₃₇) = [8,8,40,40] (2-primary exponent 8), so J(ℚ)_tors is exactly [8,8] (family_88_split_certificate.log)", ["ThisSite", "Genus2TorsionNotebook"]),
    "2.2.2.16": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4) of E₁ = E_{2,4}(t) with E₂ = E_{2,8}(−20/31) along the identity on the labelled 2-torsion, on the fibre t = Aa², t + 1/4 = Bc², t − 1/4 = Ce², (A, B, C) = (−1788961, 11195, −138818), of the locus where the Kummer images of the rational torsion of E₁ and E₂ agree completely; this fibre is a 2-covering of E_d: y² = x³ − d²x, d = 554577910 (rank 1). C_t: y² = −A(t)(k₁t − x²)(k₂(t − 1/4)² − x²)(x² + k₃(t + 1/4)²) maps onto E₂ by (x, y) ↦ (x², y) and onto E₁(t) by (x, y) ↦ (1/x², y/x³), so J is isogenous over ℚ to E₁ × E₂. [2,2,2,16] is marked over the function field of the fibre: the class of order 16 is the sum of the pullbacks of halves of the points of order 4 and 8, computed over ℚ(√22390, √69409)(n) and descending to ℚ(n). For R = P + (d, 0) + 12kP on E_d (P of order 6 mod 11 and 4 mod 13) the curve C_{x(R)/4d} has the reductions of the census curve 2.2.2.16.a (k = 0) at 11 and 13, where J(𝔽₁₁) ≅ J(𝔽₁₃) ≅ [2,2,2,16], so J(ℚ)_tors is exactly [2,2,2,16]; the G2-invariants at k = 0 and at 3P + (d, 0) differ (family_22216_split_certificate.log)", ["ThisSite"]),
    "14": ("the (3,3)-gluings, in the normal form of Bröker–Howe–Lauter–Stevenhagen (arXiv:1403.6911), of E = 26b1 (torsion ℤ/7) with the partners F that have a rational 2-torsion point. The partners anti-symplectically 3-congruent to E form a rational curve, and so does the cover on which F has a rational 2-torsion point (Γ(3) ∩ Γ₀(2) has genus 0); this gives C_v over ℚ(v) with explicit degree-3 maps onto E and F_v, so J is isogenous over ℚ to E × F_v. Pullback is injective on torsion of order prime to 3 (φ_*φ^* = [3]), so ℤ/14 ⊂ J(ℚ). Every 7- and 71-integral v ≡ 0 (mod 497) has the reductions of v = 0 (the census curve 14.b, the gluing of 26b1 and 52a1) at 7 and 71, where #J(𝔽₇) = 70 and #J(𝔽₇₁) = 4774, so J(ℚ)_tors is exactly [14]; the G2-invariants at v = 0 and v = 497 differ (family_14_split_certificate.log)", ["ThisSite"]),
    "2.10": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4) of the Kubert curve E₂ = E₁₀(t) (torsion ℤ/10) with its 5-isogenous curve E₁ = E₂/⟨2P⟩, along the isomorphism of 2-torsion induced by the isogeny. Up to a square it is C_t: y² = F(x²), with (x, y) ↦ (x², y) onto E₂ and (x, y) ↦ (1/x², y/x³) onto E₁, so J is isogenous over ℚ to E₁ × E₂. Over ℚ(t) two distinct classes of order 2 (one of them the gain of the gluing: the Kummer maps commute with the isogeny) and the pullback of 2P, of order 5, mark [2,10]. Every 7- and 11-integral t ≡ 58 (mod 77) has J(𝔽₇) ≅ J(𝔽₁₁) ≅ [10,10]; the kernel of E₁ → E₂ is μ₅ and 11 ≡ 1 (mod 5), so a rational point of order 5 on E₁ would give J(𝔽₁₁)[5] rank ≥ 3, and J(ℚ)_tors is exactly [2,10]; the G2-invariants of the members differ (family_210_split_certificate.log)", ["ThisSite"]),
    "2.14": ("the (3,3)-gluings (Bröker–Howe–Lauter–Stevenhagen normal form) of E = 294b2 (torsion ℤ/7) with the partners F that have full rational 2-torsion. They are parametrised by the genus-1 curve D: s² = 6769v⁴ − 2324v³ − 714v² − 644v + 49, whose Jacobian y² = x³ + 86436 has the point P = (−392/9, 1666/27) of infinite order. Explicit degree-3 maps onto E and F_v make J isogenous over ℚ to E × F_v, and pullback is injective on torsion of order prime to 3, so [2,14] ⊂ J(ℚ). For R_k = R₀ + 124kP (R₀ over v = 0, the census curve 2.14.b, the gluing of 294b2 and 294c4), v(R_k) ≡ 0 modulo 11 and 97, where #J(𝔽₁₁) = 112 and #J(𝔽₉₇) = 8820, so J(ℚ)_tors is exactly [2,14]; the G2-invariants at v = 0 and v = 34/825 differ (family_214_split_certificate.log)", ["ThisSite"]),
    "2.2.10": ("the (3,3)-gluings (Bröker–Howe–Lauter–Stevenhagen normal form) of E = 66c1 (torsion ℤ/10) with the partners F that have full rational 2-torsion, parametrised by the genus-1 curve D: s² = −2v⁴ + 19v³ − 12v² − 80v + 196, whose Jacobian y² = x³ + 39204 has the point P = (616, −15290) of infinite order. Explicit degree-3 maps make J isogenous over ℚ to E × F_v; pullback is injective on torsion of order prime to 3, and E and F_v are not isogenous (#E(𝔽₂₃) = 30, #F_v(𝔽₂₃) = 24), so [2,2,10] ⊂ J(ℚ). For R_k = R₀ + 48kP (R₀ over v = 0, the census curve 2.2.10.b, the gluing of 66c1 and 462f2), v(R_k) ≡ 0 modulo 23 and 47, where #J(𝔽₂₃) = 720 and #J(𝔽₄₇) = 2200, so J(ℚ)_tors is exactly [2,2,10]; the G2-invariants at v = 0 and v = 5560/3033 differ (family_2210_split_certificate.log)", ["ThisSite"]),
    "2.2.2.6": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4) of the Kubert curve E₂ = E_{2,6}(s + 3) with its 3-isogenous curve E₁ = E₂/⟨2P⟩, along the isomorphism of 2-torsion induced by the dual isogeny (the Kummer maps commute with the isogeny, so the gain is full): C_s: y² = (s² + 12)(s² − 4x²)((s − 2)²x² − (s + 6)²)((s + 2)²x² − (s − 6)²), with six rational Weierstrass points and maps (x, y) ↦ (x², y) onto E₂ and (x, y) ↦ (1/x², y/x³) onto E₁, so J is isogenous over ℚ to E₁ × E₂. Over ℚ(s), J[2] is rational and the pullback of the point of order 3 of E₂ has order 3, so [2,2,2,6] is marked. Every 13-integral s ≡ 4 (mod 13) has the reduction of the census curve 2.2.2.6.b (s = 4) at 13, where J(𝔽₁₃) ≅ [2,2,6,6]; E₁[3] contains μ₃ and 13 ≡ 1 (mod 3), so a rational point of order 3 on E₁ would give J(𝔽₁₃)[3] rank ≥ 3, and J(ℚ)_tors is exactly [2,2,2,6]; the G2-invariants of the members differ (family_2226_split_certificate.log)", ["ThisSite"]),
    "4.12": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4) of the Kubert curve E₂ = E₁₂(t) (torsion ℤ/12, P = (0,0)) with its 3-isogenous curve E₁ = E₂/⟨4P⟩, along the isomorphism of 2-torsion induced by the isogeny. Up to a square it is C_t: y² = −(6τ²+6τ+1)((2τ+1)(4τ+1)x² − (6τ+1))q(x)q(−x), q(x) = τ²x² − (6τ²+6τ+1)x + (3τ+1)², τ = t² − t, with (x, y) ↦ (x², y) onto E₂ and (x, y) ↦ (1/x², y/x³) onto E₁, so J is isogenous over ℚ to E₁ × E₂. Over ℚ(t) the pullback of P has order 12, and the gain of the gluing (the Kummer maps commute with the isogeny), computed from a half Q of 3P over the quartic field ℚ(t)(x(Q)), is a class of order 4 with coefficients in ℚ(t) whose double is not in the pullback of ⟨P⟩, so [4,12] is marked. Every 7-integral t ≡ 5 (mod 7) has J(𝔽₇) ≅ [12,12]; the kernel of E₁ → E₂ is μ₃ and 7 ≡ 1 (mod 3), so a rational point of order 3 on E₁ would give J(𝔽₇)[3] rank ≥ 3, and J(ℚ)_tors is exactly [4,12]. The census curve 4.12.a is the member t = 1/3; the G2-invariants of the members differ (family_412_split_certificate.log)", ["ThisSite"]),
    "18": ("the (3,3)-gluings, in the normal form of Bröker–Howe–Lauter–Stevenhagen (arXiv:1403.6911), of E = 54b3 (torsion ℤ/9) with the partners F that have a rational 2-torsion point. The partners anti-symplectically 3-congruent to E form a rational curve, and so does the cover on which F has a rational 2-torsion point (Γ(3) ∩ Γ₀(2) has genus 0); this gives C_v over ℚ(v) with explicit degree-3 maps onto E and F_v, so J is isogenous over ℚ to E × F_v. The map onto E has prime degree, so pullback is injective on E and ℤ/9 ⊂ J(ℚ); with the class of the quadratic factor of f_v, [18] is marked. F_v also inherits a rational point of order 3 from E, but no extra 3-torsion appears in J (ℤ/18 is not a torsion group of an elliptic curve over ℚ). Here #J(𝔽_p) = #E(𝔽_p)#F_v(𝔽_p) is always divisible by 54, so the group structure is used instead: every 5- and 13-integral v ≡ −2 (mod 65) has the reductions of v = −2 at 5 and 13, where J(𝔽₅) ≅ ℤ/54 is cyclic and J(𝔽₁₃) ≅ (ℤ/18)² has exponent 18, so J(ℚ)_tors is exactly [18]; the G2-invariants at v = −2 and v = 63 differ. The member v = 4 (outside the class) is the census curve 36.b (family_18_split_certificate.log)", ["ThisSite"]),
    "2.18": ("the (3,3)-gluings (Bröker–Howe–Lauter–Stevenhagen normal form) of E = 714i1 (torsion ℤ/9) with the partners F that have full rational 2-torsion. They are parametrised by the genus-1 curve D: s² = −5183v⁴ − 60435076v³ − 234870845178v² − 304157704212868v + 304392635498305, whose Jacobian y² = x³ + 289 has the point P = (−4, −15) of infinite order (for 54b3 this Jacobian is y² = x³ + 81, of rank 0). Explicit degree-3 maps make J isogenous over ℚ to E × F_v; pullback along the map onto E is injective (prime degree) and along the map onto F_v is injective on F_v(ℚ)[2], so [2,18] ⊂ J(ℚ). For R_k = R₀ + 18kP (R₀ = P + (0, 17) over v = −3023), v(R_k) ≡ −3023 modulo 109, 251 and 359, where J(𝔽₁₀₉) ≅ [2,2,54,54] (2-primary exponent 2), J(𝔽₂₅₁) ≅ [2,31320] (3-primary part ℤ/27) and J(𝔽₃₅₉) ≅ [2,2,180,180] (3-primary exponent 9), so J(ℚ)_tors is exactly [2,18]; the G2-invariants at v = −3023 and at v = −11563693/3107 (over 2P) differ (family_218_split_certificate.log)", ["ThisSite"]),
    # split-side sweep of 2026-10-19 (torsion_jac notes g33rat, g33ell, isopair, pow2, hlpP2, hlpES, hlpEC _2026_10_19)
    "1": ("the (3,3)-gluings, in the normal form of Bröker–Howe–Lauter–Stevenhagen (arXiv:1403.6911), of E = 37a1 (torsion trivial) with all partners F anti-symplectically 3-congruent to E. These partners form a rational curve (the twist X_E^−(3) of X(3)); its parameter w gives C_w over ℚ(w) with explicit degree-3 maps onto E and F_w, so J is isogenous over ℚ to E × F_w. Every 5- and 11-integral w ≡ 2 (mod 55) has the reductions of w = 2 at 5 and 11, where J(𝔽₅) ≅ ℤ/40 and J(𝔽₁₁) ≅ ℤ/187 have coprime orders, so J(ℚ)_tors is trivial; the G2-invariants at w = 2 and w = −53 differ (family_1_split_certificate.log)", ["ThisSite"]),
    "2": ("the (3,3)-gluings, in the normal form of Bröker–Howe–Lauter–Stevenhagen (arXiv:1403.6911), of E = 46a1 (torsion ℤ/2) with all partners F anti-symplectically 3-congruent to E. These partners form a rational curve (the twist X_E^−(3) of X(3)); its parameter w gives C_w over ℚ(w) with explicit degree-3 maps onto E and F_w, so J is isogenous over ℚ to E × F_w. The map onto E has prime degree, so pullback is injective on E and [2] ⊂ J(ℚ). Every 7- and 11-integral w ≡ 0 (mod 77) has the reductions of w = 0 at 7 and 11, where J(𝔽₇) ≅ ℤ/108 and J(𝔽₁₁) ≅ ℤ/70; the largest group embedding in both is [2], so J(ℚ)_tors is exactly [2]; the G2-invariants at w = 0 and w = 77 differ (family_2_split_certificate.log)", ["ThisSite"]),
    "3": ("the (3,3)-gluings, in the normal form of Bröker–Howe–Lauter–Stevenhagen (arXiv:1403.6911), of E = 19a3 (torsion ℤ/3) with all partners F anti-symplectically 3-congruent to E. These partners form a rational curve (the twist X_E^−(3) of X(3)); its parameter w gives C_w over ℚ(w) with explicit degree-3 maps onto E and F_w, so J is isogenous over ℚ to E × F_w. The map onto E has prime degree, so pullback is injective on E and [3] ⊂ J(ℚ); F_w also inherits a rational point of order 3 from E, but no extra 3-torsion appears in J on the class below. Every 5- and 7-integral w ≡ −1 (mod 35) has the reductions of w = −1 at 5 and 7, where J(𝔽₅) ≅ [3,3] and J(𝔽₇) ≅ ℤ/54; the largest group embedding in both is [3], so J(ℚ)_tors is exactly [3]; the G2-invariants at w = −1 and w = 34 differ (family_3_split_certificate.log)", ["ThisSite"]),
    "2.2": ("the (3,3)-gluings, in the normal form of Bröker–Howe–Lauter–Stevenhagen (arXiv:1403.6911), of E = 17a2 (torsion ℤ/2 × ℤ/2) with all partners F anti-symplectically 3-congruent to E. These partners form a rational curve (the twist X_E^−(3) of X(3)); its parameter w gives C_w over ℚ(w) with explicit degree-3 maps onto E and F_w, so J is isogenous over ℚ to E × F_w. The map onto E has prime degree, so pullback is injective on E and [2,2] ⊂ J(ℚ). Every 7- and 13-integral w ≡ 2 (mod 91) has the reductions of w = 2 at 7 and 13, where J(𝔽₇) ≅ [2,2,10] and J(𝔽₁₃) ≅ [4,76]; the largest group embedding in both is [2,2], so J(ℚ)_tors is exactly [2,2]; the G2-invariants at w = 2 and w = −89 differ (family_2_2_split_certificate.log)", ["ThisSite"]),
    "4": ("the (3,3)-gluings, in the normal form of Bröker–Howe–Lauter–Stevenhagen (arXiv:1403.6911), of E = 17a4 (torsion ℤ/4) with all partners F anti-symplectically 3-congruent to E. These partners form a rational curve (the twist X_E^−(3) of X(3)); its parameter w gives C_w over ℚ(w) with explicit degree-3 maps onto E and F_w, so J is isogenous over ℚ to E × F_w. The map onto E has prime degree, so pullback is injective on E and [4] ⊂ J(ℚ). Every 5- and 7-integral w ≡ 2 (mod 35) has the reductions of w = 2 at 5 and 7, where J(𝔽₅) ≅ ℤ/40 and J(𝔽₇) ≅ ℤ/28; the largest group embedding in both is [4], so J(ℚ)_tors is exactly [4]; the G2-invariants at w = 2 and w = −33 differ (family_4_split_certificate.log)", ["ThisSite"]),
    "5": ("the (3,3)-gluings, in the normal form of Bröker–Howe–Lauter–Stevenhagen (arXiv:1403.6911), of E = 11a3 (torsion ℤ/5) with all partners F anti-symplectically 3-congruent to E. These partners form a rational curve (the twist X_E^−(3) of X(3)); its parameter w gives C_w over ℚ(w) with explicit degree-3 maps onto E and F_w, so J is isogenous over ℚ to E × F_w. The map onto E has prime degree, so pullback is injective on E and [5] ⊂ J(ℚ). Every 5- and 7-integral w ≡ 10 (mod 35) has the reductions of w = 10 at 5 and 7, where J(𝔽₅) ≅ [5,5] and J(𝔽₇) ≅ ℤ/70; the largest group embedding in both is [5], so J(ℚ)_tors is exactly [5]; the G2-invariants at w = 10 and w = −25 differ (family_5_split_certificate.log)", ["ThisSite"]),
    "6": ("the (3,3)-gluings, in the normal form of Bröker–Howe–Lauter–Stevenhagen (arXiv:1403.6911), of E = 14a4 (torsion ℤ/6) with all partners F anti-symplectically 3-congruent to E. These partners form a rational curve (the twist X_E^−(3) of X(3)); its parameter w gives C_w over ℚ(w) with explicit degree-3 maps onto E and F_w, so J is isogenous over ℚ to E × F_w. The map onto E has prime degree, so pullback is injective on E and [6] ⊂ J(ℚ); F_w also inherits a rational point of order 3 from E, but no extra 3-torsion appears in J on the class below. Every 11- and 17-integral w ≡ −9 (mod 187) has the reductions of w = −9 at 11 and 17, where J(𝔽₁₁) ≅ [2,54] and J(𝔽₁₇) ≅ [3,84]; the largest group embedding in both is [6], so J(ℚ)_tors is exactly [6]; the G2-invariants at w = −9 and w = 178 differ (family_6_split_certificate.log)", ["ThisSite"]),
    "7": ("the (3,3)-gluings, in the normal form of Bröker–Howe–Lauter–Stevenhagen (arXiv:1403.6911), of E = 26b1 (torsion ℤ/7) with all partners F anti-symplectically 3-congruent to E. These partners form a rational curve (the twist X_E^−(3) of X(3)); its parameter w gives C_w over ℚ(w) with explicit degree-3 maps onto E and F_w, so J is isogenous over ℚ to E × F_w. The map onto E has prime degree, so pullback is injective on E and [7] ⊂ J(ℚ). Every 7- and 11-integral w ≡ 0 (mod 77) has the reductions of w = 0 at 7 and 11, where J(𝔽₇) ≅ ℤ/91 and J(𝔽₁₁) ≅ ℤ/238; the largest group embedding in both is [7], so J(ℚ)_tors is exactly [7]; the G2-invariants at w = 0 and w = 77 differ (family_7_split_certificate.log)", ["ThisSite"]),
    "2.2.2": ("the (3,3)-gluings (Bröker–Howe–Lauter–Stevenhagen normal form) of E = 17a2 (torsion ℤ/2 × ℤ/2) with the partners F that have a rational 2-torsion point. The partners anti-symplectically 3-congruent to E form a rational curve, and so does the cover on which F has a rational 2-torsion point (Γ(3) ∩ Γ₀(2) has genus 0); this gives C_v over ℚ(v) with explicit degree-3 maps onto E and F_v, so J is isogenous over ℚ to E × F_v. The map onto E has prime degree, so pullback is injective on E and [2,2] ⊂ J(ℚ); over ℚ(v) the quadratic divisors of f_v give J(ℚ)[2] of 2-rank 3, one more, so [2,2,2] is marked. Every 7- and 19-integral v ≡ −1 (mod 133) has the reductions of v = −1 at 7 and 19, where J(𝔽₇) ≅ [2,2,10] and J(𝔽₁₉) ≅ [2,2,108]; the largest group embedding in both is [2,2,2], so J(ℚ)_tors is exactly [2,2,2]; the G2-invariants at v = −1 and v = 132 differ (family_2_2_2_split_certificate.log)", ["ThisSite"]),
    "2.4": ("the (3,3)-gluings, in the normal form of Bröker–Howe–Lauter–Stevenhagen (arXiv:1403.6911), of E = 15a1 (torsion ℤ/2 × ℤ/4) with all partners F anti-symplectically 3-congruent to E. These partners form a rational curve (the twist X_E^−(3) of X(3)); its parameter w gives C_w over ℚ(w) with explicit degree-3 maps onto E and F_w, so J is isogenous over ℚ to E × F_w. The map onto E has prime degree, so pullback is injective on E and [2,4] ⊂ J(ℚ). Every 11- and 13-integral w ≡ −3 (mod 143) has the reductions of w = −3 at 11 and 13, where J(𝔽₁₁) ≅ [2,104] and J(𝔽₁₃) ≅ [4,76]; the largest group embedding in both is [2,4], so J(ℚ)_tors is exactly [2,4]; the G2-invariants at w = −3 and w = 140 differ (family_2_4_split_certificate.log)", ["ThisSite"]),
    "8": ("the (3,3)-gluings, in the normal form of Bröker–Howe–Lauter–Stevenhagen (arXiv:1403.6911), of E = 15a4 (torsion ℤ/8) with all partners F anti-symplectically 3-congruent to E. These partners form a rational curve (the twist X_E^−(3) of X(3)); its parameter w gives C_w over ℚ(w) with explicit degree-3 maps onto E and F_w, so J is isogenous over ℚ to E × F_w. The map onto E has prime degree, so pullback is injective on E and [8] ⊂ J(ℚ). Every 11- and 13-integral w ≡ 5 (mod 143) has the reductions of w = 5 at 11 and 13, where J(𝔽₁₁) ≅ ℤ/112 and J(𝔽₁₃) ≅ [2,2,40]; the largest group embedding in both is [8], so J(ℚ)_tors is exactly [8]; the G2-invariants at w = 5 and w = −138 differ (family_8_split_certificate.log)", ["ThisSite"]),
    "3.3": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4) of the Hesse-form curve E_t: y² + 3txy + (t³ − 1)y = x³ (P = (0,0) of order 3, E[3] = ⟨P⟩ ⊕ μ₃ with μ₃ over x = −(t² + t + 1)) with its 3-isogenous curve E₁ = E/μ₃, along the isomorphism of 2-torsion induced by the isogeny. A model is C_t: y² = (t³ + 3t² + 3t + 2)x⁶ − (3t⁴ + 15t³ + 45t² + 69t + 30)x⁴ + (6t⁴ + 75t³ + 225t² + 273t + 150)x² − 3t⁴ + 3t³ + 9t² − 15t + 6, with (x, y) ↦ (x², y) onto E and (x, y) ↦ (1/x², y/x³) onto E₁, so J is isogenous over ℚ to E × E₁. Over ℚ(t) the pullbacks of P and of its image in E₁ (both of order 3) mark [3,3]. Every 5-integral t ≡ 2 (mod 5) has J(𝔽₅) ≅ [3,3], of order 9, so J(ℚ)_tors is exactly [3,3]. The census curve 3.3.b is the member t = −8; the G2-invariants of the members differ (family_3_3_split_certificate.log)", ["ThisSite"]),
    "9": ("the (3,3)-gluings, in the normal form of Bröker–Howe–Lauter–Stevenhagen (arXiv:1403.6911), of E = 54b3 (torsion ℤ/9) with all partners F anti-symplectically 3-congruent to E. These partners form a rational curve (the twist X_E^−(3) of X(3)); its parameter w gives C_w over ℚ(w) with explicit degree-3 maps onto E and F_w, so J is isogenous over ℚ to E × F_w. The map onto E has prime degree, so pullback is injective on E and [9] ⊂ J(ℚ); F_w also inherits a rational point of order 3 from E, but no extra 3-torsion appears in J on the class below. Every 5- and 7-integral w ≡ −2 (mod 35) has the reductions of w = −2 at 5 and 7, where J(𝔽₅) ≅ [9,9] and J(𝔽₇) ≅ ℤ/54; the largest group embedding in both is [9], so J(ℚ)_tors is exactly [9]; the G2-invariants at w = −2 and w = 33 differ (family_9_split_certificate.log)", ["ThisSite"]),
    "10": ("the (3,3)-gluings, in the normal form of Bröker–Howe–Lauter–Stevenhagen (arXiv:1403.6911), of E = 66c1 (torsion ℤ/10) with all partners F anti-symplectically 3-congruent to E. These partners form a rational curve (the twist X_E^−(3) of X(3)); its parameter w gives C_w over ℚ(w) with explicit degree-3 maps onto E and F_w, so J is isogenous over ℚ to E × F_w. The map onto E has prime degree, so pullback is injective on E and [10] ⊂ J(ℚ). Every 7- and 13-integral w ≡ 1 (mod 91) has the reductions of w = 1 at 7 and 13, where J(𝔽₇) ≅ [2,20] and J(𝔽₁₃) ≅ ℤ/190; the largest group embedding in both is [10], so J(ℚ)_tors is exactly [10]; the G2-invariants at w = 1 and w = −90 differ (family_10_split_certificate.log)", ["ThisSite"]),
    "2.6": ("the (3,3)-gluings, in the normal form of Bröker–Howe–Lauter–Stevenhagen (arXiv:1403.6911), of E = 30a2 (torsion ℤ/2 × ℤ/6) with all partners F anti-symplectically 3-congruent to E. These partners form a rational curve (the twist X_E^−(3) of X(3)); its parameter w gives C_w over ℚ(w) with explicit degree-3 maps onto E and F_w, so J is isogenous over ℚ to E × F_w. The map onto E has prime degree, so pullback is injective on E and [2,6] ⊂ J(ℚ); F_w also inherits a rational point of order 3 from E, but no extra 3-torsion appears in J on the class below. Every 11- and 13-integral w ≡ −4 (mod 143) has the reductions of w = −4 at 11 and 13, where J(𝔽₁₁) ≅ [2,54] and J(𝔽₁₃) ≅ [2,6,12]; the largest group embedding in both is [2,6], so J(ℚ)_tors is exactly [2,6]; the G2-invariants at w = −4 and w = 139 differ (family_2_6_split_certificate.log)", ["ThisSite"]),
    "12": ("the (3,3)-gluings, in the normal form of Bröker–Howe–Lauter–Stevenhagen (arXiv:1403.6911), of E = 90c3 (torsion ℤ/12) with all partners F anti-symplectically 3-congruent to E. These partners form a rational curve (the twist X_E^−(3) of X(3)); its parameter w gives C_w over ℚ(w) with explicit degree-3 maps onto E and F_w, so J is isogenous over ℚ to E × F_w. The map onto E has prime degree, so pullback is injective on E and [12] ⊂ J(ℚ); F_w also inherits a rational point of order 3 from E, but no extra 3-torsion appears in J on the class below. Every 11- and 13-integral w ≡ −16 (mod 143) has the reductions of w = −16 at 11 and 13, where J(𝔽₁₁) ≅ ℤ/180 and J(𝔽₁₃) ≅ [3,84]; the largest group embedding in both is [12], so J(ℚ)_tors is exactly [12]; the G2-invariants at w = −16 and w = 127 differ (family_12_split_certificate.log)", ["ThisSite"]),
    "15": ("the construction of the ℤ/21 entry of HLP 2000 (Lemma 11 and Prop. 4) with the Kubert curve E₅(t) (torsion ℤ/5; short model y² = x³ + Ax + B, A = −27c₄, B = −54c₆) in place of E₇: E₃: y² = x³ + (x − B²/A³)² has a point of order 3 and 2-torsion Galois-isomorphic to that of E₅, and C_t: y² = A⁷ − 3A⁵Bx² + (A⁶ + 3A³B²)x⁴ − AB³x⁶ maps onto E₃ by (x, y) ↦ (x², y) and onto E₅ by (x, y) ↦ (1/x², y/x³), so J is isogenous over ℚ to E₃ × E₅. The pullbacks of the points of order 5 and 3 mark [15] over ℚ(t). Every 7- and 11-integral t ≡ 4 (mod 77) has #J(𝔽₇) = 60 and #J(𝔽₁₁) = 225, so J(ℚ)_tors is exactly [15]; the G2-invariants of the members differ (family_15_split_certificate.log)", ["ThisSite", "HLP2000"]),
    "2.2.2.2": ("bielliptic curves with six rational Weierstrass points and one elliptic quotient fixed (the Howe–Leprévost–Poonen (2,2)-gluing, HLP 2000, of E = 45a2 and E₂(m) along (eᵢ, 0) ↦ (1/rᵢ², 0), with full gain): C_m: y² = −3m(m − 1)(m − 16)(x² − r₁²)(x² − r₂²)(x² − r₃²), r₁ = m² − 16, r₂ = m² − 2m + 16, r₃ = −m² + 32m − 16 (the lines through (1 : 1 : 1) on the conic r₃² − r₁² = 16(r₂² − r₁²), which makes the quotient by x ↦ −x isomorphic to E: Y² = (u + 4)(u + 13/4)(u − 8)); (x, y) ↦ (μx² + k, μy/s) maps C_m onto E (checked identity) and (x, y) ↦ (1/x², y/x³) onto E₂(m), so J is isogenous over ℚ to E × E₂(m). Over ℚ(m) the six Weierstrass points ±rᵢ are rational, so J[2] is rational and [2,2,2,2] is marked. Every 11- and 17-integral m ≡ −2 (mod 187) has the reductions of m = −2 (the census curve 2.2.2.2.c) at 11 and 17, where J(𝔽₁₁) ≅ [2,2,2,16] and J(𝔽₁₇) ≅ [2,2,10,10]; the largest group embedding in both is [2,2,2,2], so J(ℚ)_tors is exactly [2,2,2,2]; the G2-invariants of the members differ (family_2_2_2_2_split_certificate.log)", ["ThisSite"]),
    "2.2.4": ("the (3,3)-gluings (Bröker–Howe–Lauter–Stevenhagen normal form) of E = 15a1 (torsion ℤ/2 × ℤ/4) with the partners F that have a rational 2-torsion point. The partners anti-symplectically 3-congruent to E form a rational curve, and so does the cover on which F has a rational 2-torsion point (Γ(3) ∩ Γ₀(2) has genus 0); this gives C_v over ℚ(v) with explicit degree-3 maps onto E and F_v, so J is isogenous over ℚ to E × F_v. The map onto E has prime degree, so pullback is injective on E and [2,4] ⊂ J(ℚ); over ℚ(v) the quadratic divisors of f_v give J(ℚ)[2] of 2-rank 3, one more, so [2,2,4] is marked. Every 11- and 17-integral v ≡ 4 (mod 187) has the reductions of v = 4 at 11 and 17, where J(𝔽₁₁) ≅ [2,2,40] and J(𝔽₁₇) ≅ [2,4,44]; the largest group embedding in both is [2,2,4], so J(ℚ)_tors is exactly [2,2,4]; the G2-invariants at v = 4 and v = −183 differ (family_2_2_4_split_certificate.log)", ["ThisSite"]),
    "2.8": ("the (3,3)-gluings, in the normal form of Bröker–Howe–Lauter–Stevenhagen (arXiv:1403.6911), of E = 210e2 (torsion ℤ/2 × ℤ/8) with all partners F anti-symplectically 3-congruent to E. These partners form a rational curve (the twist X_E^−(3) of X(3)); its parameter w gives C_w over ℚ(w) with explicit degree-3 maps onto E and F_w, so J is isogenous over ℚ to E × F_w. The map onto E has prime degree, so pullback is injective on E and [2,8] ⊂ J(ℚ). Every 11- and 13-integral w ≡ −1 (mod 143) has the reductions of w = −1 at 11 and 13, where J(𝔽₁₁) ≅ [2,56] and J(𝔽₁₃) ≅ [2,8,16]; the largest group embedding in both is [2,8], so J(ℚ)_tors is exactly [2,8]; the G2-invariants at w = −1 and w = 142 differ (family_2_8_split_certificate.log)", ["ThisSite"]),
    "4.4": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4) of the X₁(4) curve E: y² + xy − by = x³ − bx² (P = (0,0) of order 4) at b = t(t − 1)³/(3 − 4t), where E has a rational 3-isogeny (kernel over x = (t − 1)³/(3 − 4t)), with E₁ = E/C₃, along the isomorphism of 2-torsion induced by the isogeny. A model is C_t: y² = F(x²), with (x, y) ↦ (x², y) onto E and (x, y) ↦ (1/x², y/x³) onto E₁, so J is isogenous over ℚ to E × E₁. Over ℚ(t) the pullback of P has order 4, and the gain of the gluing (the Kummer maps commute with the isogeny), computed from a half Q of P over the quartic field ℚ(t)(x(Q)), is a class of order 4 with coefficients in ℚ(t) independent of it, so [4,4] is marked (the pullbacks alone give [2,4]). Every 7-integral t ≡ 2 (mod 7) has J(𝔽₇) ≅ [4,4], of order 16, so J(ℚ)_tors is exactly [4,4]; the G2-invariants of the members differ (family_4_4_split_certificate.log)", ["ThisSite"]),
    "16": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4) of E₁ = 15a4 (torsion ℤ/8, P = (2, 6); 2-torsion field ℚ(i), roots 3/4 and θ₁ = −1 ± 6i in the monic model) with the curves E₂(s): y² = x(x² + (6 + 24s − 6s²)x + 45(s² + 1)²) = x(x − θ₂)(x − θ₂′), θ₂ = −(3 − 6i)(1 + si)², along (3/4, θ₁, θ₁′) ↦ (0, θ₂, θ₂′): the Kummer class of (0, 0) on E₂(s) equals that of P (−θ₂ = (2 − θ₁)(1 + si)²), which is the gain of the gluing. Up to a square C_s: y² = (s² − 11s − 1)((s² + s − 1)x² + 1)(144(s² + 1)²x⁴ + 24(11s² + 4s − 11)x² + 125), with (x, y) ↦ (x², y) onto E₂(s) and (x, y) ↦ (1/x², y/x³) onto E₁, so J is isogenous over ℚ to E₁ × E₂(s). The sum of the pullbacks of a half of P and a half of (0, 0), computed over a field of degree 8, has coefficients in ℚ(s) and order 16, so ℤ/16 is marked over ℚ(s). Every 7- and 23-integral s ≡ 1 (mod 161) has #J(𝔽₇) = 80 and #J(𝔽₂₃) = 432, so J(ℚ)_tors is exactly [16]; the G2-invariants of the members differ. The member s = 0 (E₂ = 180a2) is the census curve 16.b (family_16_split_certificate.log)", ["ThisSite"]),
    "3.6": ("a twisted Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4) of the curves of the [6,6] family, E: y² + 3λxy + (λ³ − 1)y = x³ at λ = (2t³ + 1)/(3t²) (P of order 3, T of order 2) and E₁ = E/μ₃, along φ ∘ s, where φ: E → E₁ is the 3-isogeny and s is the automorphism of E[2] fixing T and swapping the other two points of order 2 (Galois-equivariant, as in HLP's Corollary 6); the swap removes the 2-torsion gain. A model is C_t: y² = F(x²) = c(x² − r)F₂(x²) with F₂ quadratic, with (x, y) ↦ (x², y) onto E and (x, y) ↦ (1/x², y/x³) onto E₁, so J is isogenous over ℚ to E × E₁. Over ℚ(t) the pullbacks of P + T (order 6) and of φ(P) (order 3) mark [3,6]. Every t ≡ 234 (mod 935), integral at 5, 11 and 17, has J(𝔽₅) ≅ [6,6], so the odd part of J(ℚ)_tors is the marked (ℤ/3)² and its 2-part is elementary. With F₂ = c₂X² + c₁X + c₀, c₀/c₂ = n² is a square in ℚ(t), and the Galois action on the six roots of f_t is given by the quadratic characters of r, c₁² − 4c₀c₂ and −c₁/c₂ + 2n; their Legendre symbols at 5, 11 and 17 generate (ℤ/2)³, and only the class [x² − r, 0] is invariant, so J(ℚ)[2] = ℤ/2 and J(ℚ)_tors is exactly [3,6]. The census curve 3.6.b is the member t = 1/4; the G2-invariants of the members differ (family_3_6_split_certificate.log)", ["ThisSite"]),
    "20": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4) of E₁ = 66c1 (torsion ℤ/10, non-rational 2-torsion over ℚ(√33)) with the Kubert curve E₂ = E₄(u), u = (33s² − 1)/16, so that 16u + 1 = 33s² and the 2-torsion fields agree (the ℤ/20 entry of HLP 2000, Table 1, on a line of its ℙ²), along the Galois isomorphism of 2-torsion fixing the rational points. The HLP sextic has coefficients in ℚ(s); up to scaling it is C_s: y² = F(x²), with (x, y) ↦ (x², y) onto E₂ and (x, y) ↦ (1/x², y/x³) onto E₁, so J is isogenous over ℚ to E₁ × E₂. Over ℚ(s) the pullbacks of the points of order 10 and 4 (glued along their 2-torsion) mark [20]. Here #J(𝔽_p) is always divisible by 40, so the group structure is used: every 5- and 19-integral s ≡ 2 (mod 95) has J(𝔽₅) ≅ ℤ/80 (cyclic) and J(𝔽₁₉) ≅ [20,20] (exponent 20), so J(ℚ)_tors is exactly [20]; the G2-invariants of the members differ. The member s = 1 (outside the class) has torsion [40], a 2-power gain of the gluing (family_20_split_certificate.log)", ["ThisSite", "HLP2000"]),
    "21": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Lemma 11 and Prop. 4) of the Kubert curve E₇(t) (torsion ℤ/7; short model y² = x³ + Ax + B, A = −27c₄, B = −54c₆) with the curve E₃: y² = x³ + (x − B²/A³)² of Lemma 11, which has a point of order 3 and 2-torsion Galois-isomorphic to that of E₇: C_t: y² = A⁷ − 3A⁵Bx² + (A⁶ + 3A³B²)x⁴ − AB³x⁶, with (x, y) ↦ (x², y) onto E₃ and (x, y) ↦ (1/x², y/x³) onto E₇, so J is isogenous over ℚ to E₃ × E₇. The pullbacks of the points of order 7 and 3 mark [21] over ℚ(t). Every 5-integral t ≡ 2 (mod 5) has #J(𝔽₅) = 21, so J(ℚ)_tors is exactly [21]; the G2-invariants of the members differ (family_21_split_certificate.log)", ["ThisSite", "HLP2000"]),
    "2.2.6": ("the (3,3)-gluings (Bröker–Howe–Lauter–Stevenhagen normal form) of E = 30a2 (torsion ℤ/2 × ℤ/6) with the partners F that have a rational 2-torsion point. The partners anti-symplectically 3-congruent to E form a rational curve, and so does the cover on which F has a rational 2-torsion point (Γ(3) ∩ Γ₀(2) has genus 0); this gives C_v over ℚ(v) with explicit degree-3 maps onto E and F_v, so J is isogenous over ℚ to E × F_v. The map onto E has prime degree, so pullback is injective on E and [2,6] ⊂ J(ℚ); over ℚ(v) the quadratic divisors of f_v give J(ℚ)[2] of 2-rank 3, one more, so [2,2,6] is marked. Every 13- and 17-integral v ≡ 3 (mod 221) has the reductions of v = 3 at 13 and 17, where J(𝔽₁₃) ≅ [2,6,12] and J(𝔽₁₇) ≅ [2,2,54]; the largest group embedding in both is [2,2,6], so J(ℚ)_tors is exactly [2,2,6]; the G2-invariants at v = 3 and v = −218 differ. The member v = −1 (outside the class) is the census curve 2.2.6.b (family_2_2_6_split_certificate.log)", ["ThisSite"]),
    "2.12": ("the (3,3)-gluings (Bröker–Howe–Lauter–Stevenhagen normal form) of E = 90c3 (torsion ℤ/12) with the partners F that have a rational 2-torsion point. The partners anti-symplectically 3-congruent to E form a rational curve, and so does the cover on which F has a rational 2-torsion point (Γ(3) ∩ Γ₀(2) has genus 0); this gives C_v over ℚ(v) with explicit degree-3 maps onto E and F_v, so J is isogenous over ℚ to E × F_v. The map onto E has prime degree, so pullback is injective on E and [12] ⊂ J(ℚ); over ℚ(v) the quadratic divisors of f_v give J(ℚ)[2] of 2-rank 2, one more, so [2,12] is marked. Every 7- and 11-integral v ≡ 4 (mod 77) has the reductions of v = 4 at 7 and 11, where J(𝔽₇) ≅ [2,36] and J(𝔽₁₁) ≅ [12,12]; the largest group embedding in both is [2,12], so J(ℚ)_tors is exactly [2,12]; the G2-invariants at v = 4 and v = −73 differ (family_2_12_split_certificate.log)", ["ThisSite"]),
    "24": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4; the case N = 8, N′ = 6 of §3.5) of E = E₈(3/2) = 21a3 (torsion ℤ/8) with the Kubert curves F_s = E₆(s) on the conic (s + 1)(9s + 1) = 7w², s = (1 − 7m²)/(7m² − 9): C_m: y² = c₂F(c₁x² − 1, c₂x²) with c₁, c₂ ∈ ℚ(m) and F(X, Z) = X³ + pXZ² + qZ³ (E: y² = z³ + pz + q). The maps (x, y) ↦ (1/x², y/x³), (x², y) onto E and F_s make J isogenous over ℚ to E × F_s, and the pullbacks of the points of order 8 and 6 generate ℤ/24 over ℚ(m). Every 5- and 17-integral m ≡ 56 (mod 85) has J(𝔽₅) = ℤ/48 (cyclic 2-part) and J(𝔽₁₇) = [24,24] (2-primary exponent 8), so J(ℚ)_tors is exactly [24]; the G2-invariants of the members differ. The member m = −1 (outside the class) is the census curve 48.a, where the gain of HLP Prop. 12 gives [48] (family_24_split_certificate.log)", ["ThisSite", "HLP2000"]),
    "5.5": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4) of the X₁(5) curve E: y² + (1 − s)xy − sy = x³ − sx² (P = (0,0) of order 5) at s = t⁵ with its 5-isogenous curve E₁ = E/⟨P⟩, along the isomorphism of 2-torsion induced by the isogeny. The kernel of E₁ → E is μ₅, and for s = t⁵ the curve E₁ has a rational point Q₁ of order 5, so E₁[5] = ⟨Q₁⟩ ⊕ μ₅. A model is C_t: y² = −s²(s² + 1)x⁶ + (s⁶ − 6s⁵ − 6s⁴ − 6s² + 6s + 1)x⁴ − (2s⁶ + 36s⁵ − 15s⁴ − 15s² − 36s + 2)x² + s⁶ − 22s⁵ + 120s⁴ + 120s² + 22s + 1 with s = t⁵, with (x, y) ↦ (x², y) onto E and (x, y) ↦ (1/x², y/x³) onto E₁, so J is isogenous over ℚ to E × E₁; at t = 1 it is HLP's curve y² = −2x⁶ − 10x⁴ + 26x² + 242 (X₀(22), Corollary 5), the census curve 5.5.a. Over ℚ(t) the pullbacks of P and Q₁ mark [5,5]. Every 3-integral t ≡ 1 (mod 3) has J(𝔽₃) ≅ [5,5], of order 25, so J(ℚ)_tors is exactly [5,5]; the G2-invariants of the members differ (family_5_5_split_certificate.log)", ["ThisSite", "HLP2000"]),
    "3.9": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4) of the Kubert curve E = E₉(t) (torsion ℤ/9, P = (0,0)) with its 3-isogenous curve E₁ = E/⟨3P⟩, along the isomorphism of 2-torsion induced by the isogeny; E₁[3] = ⟨φ(P)⟩ ⊕ μ₃. A model is C_t: y² = F(x²), with (x, y) ↦ (x², y) onto E and (x, y) ↦ (1/x², y/x³) onto E₁, so J is isogenous over ℚ to E × E₁. Over ℚ(t) the pullbacks of P (order 9) and of φ(P) (order 3) mark [3,9]. Here #J(𝔽_p) = #E(𝔽_p)² is always divisible by 81, so the group structure is used instead: every 7-integral t ≡ 2 (mod 7) has J(𝔽₇) ≅ [3,3,9]; J(ℚ)[3] = E(ℚ)[3] ⊕ E₁(ℚ)[3] has rank at most 2, and neither [9,9] nor [3,27] embeds in [3,3,9], so J(ℚ)_tors is exactly [3,9]; the G2-invariants of the members differ (family_3_9_split_certificate.log)", ["ThisSite"]),
    "27": ("the (3,3)-gluings, in the normal form of Bröker–Howe–Lauter–Stevenhagen (arXiv:1403.6911), of E = 54b3 (torsion ℤ/9, P₉ = (9,19)) with the partners F_w anti-symplectically 3-congruent to E (the family of the split [9] record). Here the class of order 27 is a 3-power gain of the gluing, not a pullback: with π = φ₁^* + φ₂^* and π̂ = (φ₁_*, φ₂_*), the rational points x of the fibre π̂^{-1}(P₉ ± P₃, ±T) (T the rational 3-torsion point of F_w) satisfy 3x = φ₁^*(P₉). Translation by φ₁^*(P₃) acts freely on this genus-1 locus (a twist of the modular curve of Γ(3) ∩ Γ₁(9); its untwisted form {Q ∈ F_w : 3Q = T} is computed to have genus 1), and its quotient is the cube curve C: z³ = 4g(w), g = 292w³ + 207w² − 378w + 135, read off from the 3-isogeny descent classes (y(P₉) = 4 on E, A₃(F_w) = 2g(w) mod cubes). Jac(C): y² = x³ − 972 has rank 1, and the cover is the 3-isogeny from y² = x³ + 36. At R₀ = (−3/2, 9) and S = (3/7, 36/7) the Jacobian has J(ℚ)_tors = ℤ/27, and both classes lie on the component over C; the locus is an étale triple cover of C, so with a point over R₀ as origin it is an isogeny onto (C, R₀), the points of C(ℚ) that lift form a coset R₀ + H, and every R_k = R₀ + 2k(S − R₀) lifts, i.e. carries a rational class of order 27. S − R₀ has order 2 modulo 7, so w(R_k) ≡ 2 (mod 7), where J(𝔽₇) ≅ ℤ/27; hence J(ℚ)_tors is exactly [27]. The G2-invariants at k = 0, ±1 differ (family_27_split_certificate.log)", ["ThisSite"]),
    "30": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4) of E₁ = 66c1 (torsion ℤ/10, non-rational 2-torsion over ℚ(√33)) with the Kubert curve E₂ = E₆(u), u = (33s² − 1)/(9 − 33s²) (the line through u = −1 on the conic Δ₁₀w² = (u + 1)(9u + 1) of HLP 2000, §3.5), along the Galois isomorphism of 2-torsion fixing the rational points. Up to scaling the HLP sextic is C_s: y² = F(x²), with (x, y) ↦ (x², y) onto E₂ and (x, y) ↦ (1/x², y/x³) onto E₁, so J is isogenous over ℚ to E₁ × E₂. Over ℚ(s) the pullbacks of the points of order 10 and 6 mark [30]. Here #J(𝔽_p) is always divisible by 60, so the group structure is used: every 7- and 13-integral s ≡ 1 (mod 91) has J(𝔽₇) ≅ [2,30] and J(𝔽₁₃) ≅ ℤ/120 (cyclic), so J(ℚ)_tors is exactly [30]; the G2-invariants of the members differ. The census curve 30.b is the member s = −1/3 (family_30_split_certificate.log)", ["ThisSite", "HLP2000"]),
    "2.2.2.4": ("bielliptic curves with six rational Weierstrass points and the quotient E = 21a1 (torsion ℤ/2 × ℤ/4) fixed (the Howe–Leprévost–Poonen (2,2)-gluing, HLP 2000, of E and E₂(m), with full gain): C_m: y² = −m(m − 1)(7m − 16)(x² − r₁²)(x² − r₂²)(x² − r₃²), r₁ = m² − 16/7, r₂ = m² − 2m + 16/7, r₃ = −m² + 32m/7 − 16/7 (the lines through (1 : 1 : 1) on the conic r₃² − r₁² = (16/7)(r₂² − r₁²)); (x, y) ↦ (μx² + k, μy/s) maps C_m onto E: Y² = (u + 2)(u + 1/4)(u − 2) and (x, y) ↦ (1/x², y/x³) onto E₂(m), so J is isogenous over ℚ to E × E₂(m). Over ℚ(m), J[2] is rational and the pullback of the point (−1, −1) of order 4 has order 4, so [2,2,2,4] is marked. E₂(m) has the same 2-Kummer images as E, so it also contains ℤ/2 × ℤ/4 and #J(𝔽_p) is always divisible by 64; the group structure is used instead: every 11- and 101-integral m ≡ −2 (mod 1111) has the reductions of m = −2 (the census curve 2.2.2.4.b, with E₂ = 42a2) at 11 and 101, where J(𝔽₁₁) ≅ [2,2,2,16] and J(𝔽₁₀₁) ≅ [2,2,4,572]; the largest group embedding in both is [2,2,2,4], so J(ℚ)_tors is exactly [2,2,2,4]; the G2-invariants of the members differ. The member m = 2 (outside the class) is the census curve 2.2.2.8.b (family_2_2_2_4_split_certificate.log)", ["ThisSite"]),
    "2.2.8": ("the (3,3)-gluings (Bröker–Howe–Lauter–Stevenhagen normal form) of E = 210e2 (torsion ℤ/2 × ℤ/8) with the partners F that have a rational 2-torsion point. The partners anti-symplectically 3-congruent to E form a rational curve, and so does the cover on which F has a rational 2-torsion point (Γ(3) ∩ Γ₀(2) has genus 0); this gives C_v over ℚ(v) with explicit degree-3 maps onto E and F_v, so J is isogenous over ℚ to E × F_v. The map onto E has prime degree, so pullback is injective on E and [2,8] ⊂ J(ℚ); over ℚ(v) the quadratic divisors of f_v give J(ℚ)[2] of 2-rank 3, one more, so [2,2,8] is marked. Every 11- and 13-integral v ≡ −2 (mod 143) has the reductions of v = −2 at 11 and 13, where J(𝔽₁₁) ≅ [2,2,40] and J(𝔽₁₃) ≅ [2,8,16]; the largest group embedding in both is [2,2,8], so J(ℚ)_tors is exactly [2,2,8]; the G2-invariants at v = −2 and v = 141 differ (family_2_2_8_split_certificate.log)", ["ThisSite"]),
    "2.4.4": ("a Howe–Leprévost–Poonen (2,2)-self-gluing (HLP 2000, Prop. 4; the construction of their Corollary 6) of a curve with ℤ/2 × ℤ/4: C_s: y² = −(s⁴ + 1)(x² + 1)(x² − s⁴)(s⁴x² − 1) = F(x²), F(X) = X³F(1/X), so (x, y) ↦ (x², y) and (x, y) ↦ (1/x², y/x³) both map C_s onto E_s: Y² = F(X), and J is isogenous over ℚ to E_s × E_s. E_s is the Kubert curve E_{2,4}(t) at t = m/(2(m² + 1)), m = (s + 1)/(s − 1), and the gluing fixes 2P and swaps the other two points of order 2. On this locus the Kummer class of the point P of order 4 is invariant under the swap (1 − 16t² is a square), so the halves of P are defined over a quadratic field and the pullback of a half to both factors is a rational class of order 4; with the pullback of P (order 4) and [x² − s⁴, 0], [2,4,4] is marked over ℚ(s). Here #J(𝔽_p) = #E_s(𝔽_p)² is always divisible by 64, so the group structure is used instead: every s ≡ 86 (mod 287), integral at 7 and 41, has J(𝔽₇) ≅ [2,4,8] and J(𝔽₄₁) ≅ [4,4,12,12], and the largest group embedding in both is [2,4,4], so J(ℚ)_tors is exactly [2,4,4]. The census curve 2.4.4.b is the member s = 2; the G2-invariants of the members differ (family_2_4_4_split_certificate.log)", ["ThisSite"]),
    "2.16": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4) of E₁ = 210e2 (torsion ℤ/2 × ℤ/8, P = (244, 3658), monic roots −36, 31/4, 28) with the curves E₂(s): Y² = X(X + 70s²)(X + 105), along (−36, 31/4, 28) ↦ (−70s², −105, 0): the Kummer class of (0, 0) on E₂(s) is (70, 105, 6), that of P, which is the gain of the gluing. Up to a square C_s: y² = (128 − 27s²)((8s² − 12)x² − 5)(35s²x² − 32)(140x² − 27), with (x, y) ↦ (x², y) onto E₂(s) and (x, y) ↦ (1/x², y/x³) onto E₁, so J is isogenous over ℚ to E₁ × E₂(s). The sum of the pullbacks of halves of P and of (0, 0), computed over ℚ(√70, √105)(s), has coefficients in ℚ(s) and order 16; with the pullback of (−36, 18) it marks [2,16] over ℚ(s). Here #J(𝔽_p) is always divisible by 64, so the group structure is used instead: every 11- and 13-integral s ≡ 67 (mod 143) has J(𝔽₁₁) ≅ [8,16] and J(𝔽₁₃) ≅ [2,2,80], so J(ℚ)_tors is exactly [2,16]; the G2-invariants of the members differ (family_2_16_split_certificate.log)", ["ThisSite"]),
    "4.8": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4) of E₁ = E_{2,4}(u/4) (P₁ = (0, 0) of order 4) with E₂ = 210e2 (torsion ℤ/2 × ℤ/8, P₂ = (244, 3658)) along an isomorphism of 2-torsion that sends 2P₁ to a 2-torsion point other than 4P₂: C_u: y² = −(81u² + 862u + 81)(81x² − u)(1024x² + (u − 1)²)(700x² + (u + 1)²), with (x, y) ↦ (x², y) onto E₂ and (x, y) ↦ (1/x², y/x³) onto E₁, so J is isogenous over ℚ to E₁ × E₂. The pullbacks of P₁ and P₂ generate [4,8] over ℚ(u) (no gain is needed). Here #J(𝔽_p) is always divisible by 128, so the group structure is used instead: every 11-, 13- and 41-integral u ≡ 3700 (mod 5863) has J(𝔽₁₁) ≅ [2,4,16], J(𝔽₁₃) ≅ [8,16] and J(𝔽₄₁) ≅ [8,8,24], and the largest group embedding in all three is [4,8], so J(ℚ)_tors is exactly [4,8]; the G2-invariants of the members differ (family_4_8_split_certificate.log)", ["ThisSite"]),
    "35": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4, §3.6) of E = E₇(−1) = 26b1 (torsion ℤ/7) with the Kubert curves F_t = E₅(t) along a Galois-module isomorphism F_t[2] → E[2]. The pairs (t, ψ) form the curve X′ that HLP show is 3-isogenous to y² = −26t(t² − 11t − 1); here X′ = EM: y² = x³ + x² − 901x − 7461 (conductor 54080, rank 2), and ψ is given by a Tschirnhausen transformation φ(z) = c₁z + c₂(z² + 2p/3) with c₁, c₂ ∈ ℚ(EM). In closed form the gluing is C_R: y² = c₂F(c₁x² − 1, c₂x²), F(X, Z) = X³ + pXZ² + qZ³ (E: y² = z³ + pz + q); (x, y) ↦ (1/x², y/x³) and (x, y) ↦ (x², y) map C_R onto E and F_t, so J is isogenous over ℚ to E × F_t, and the pullbacks are injective, so ℤ/35 ⊂ J(ℚ). For R = (1 + 3k)P, P = (91, −820) (t = 32/13), the curve has the reduction of C_P at 3, where #J(𝔽₃) = 35 (forced: #E(𝔽₃) = 7, #F_t(𝔽₃) = 5), so J(ℚ)_tors is exactly [35]; the G2-invariants at P and 2P differ. The census curve 35.a is the member at (−25, 8) (family_35_split_certificate.log)", ["ThisSite", "HLP2000"]),
    "3.12": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4) of E₁ = 90c3 (torsion ℤ/12, non-rational 2-torsion over ℚ(√−15)) with the Kubert curve E₂ = E₆(u), u = (−15s² − 1)/(9 + 15s²) (a line through u = −1 on the conic Δ₁₂w² = (u + 1)(9u + 1) of HLP 2000, §3.5), along the Galois isomorphism of 2-torsion fixing the rational points. Up to scaling the HLP sextic is C_s: y² = F(x²), with (x, y) ↦ (x², y) onto E₂ and (x, y) ↦ (1/x², y/x³) onto E₁, so J is isogenous over ℚ to E₁ × E₂. Over ℚ(s) the pullbacks of the points of order 12 and 6 generate [3,12]. Here #J(𝔽_p) is always divisible by 72, so the group structure is used: every 7- and 11-integral s ≡ −9 (mod 77) has J(𝔽₇) ≅ [12,12] and J(𝔽₁₁) ≅ [3,24] (cyclic 2-part), so J(ℚ)_tors is exactly [3,12]; the G2-invariants of the members differ. The census curve 3.12.a is the member s = 1/3 (family_3_12_split_certificate.log)", ["ThisSite", "HLP2000"]),
    "6.6": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4) of the Hesse-form curve E: y² + 3λxy + (λ³ − 1)y = x³ at λ = (2t³ + 1)/(3t²), where E has the point P = (0,0) of order 3, a point T of order 2 with x(T) = −((t³ − 1)/(3t²))² and E[3] = ⟨P⟩ ⊕ μ₃, with its 3-isogenous curve E₁ = E/μ₃, along the isomorphism of 2-torsion induced by the isogeny. A model is C_t: y² = F(x²) = c(x² − r)q(x)q(−x) over ℚ(t), with (x, y) ↦ (x², y) onto E and (x, y) ↦ (1/x², y/x³) onto E₁, so J is isogenous over ℚ to E × E₁. Over ℚ(t) the pullbacks of P + T and of its image in E₁ (both of order 6) and the class [q, 0] (the gain of the gluing: the Kummer maps commute with the isogeny) mark [6,6]. Every 5-integral t ≡ 3 (mod 5) has J(𝔽₅) ≅ [6,6], of order 36, so J(ℚ)_tors is exactly [6,6]. The census curve 6.6.b is the member t = −2; the G2-invariants of the members differ (family_6_6_split_certificate.log)", ["ThisSite"]),
    "36": ("the (3,3)-gluings, in the normal form of Bröker–Howe–Lauter–Stevenhagen (arXiv:1403.6911), of E = 90c3 (torsion ℤ/12) with the partners F_w anti-symplectically 3-congruent to E (the family of the split [12] record), on the locus where F_w has a rational point Q of order 9 with 3Q = T, T the rational 3-torsion point of F_w. Then φ₁^*(ℤ/12) and φ₂^*(Q) generate ℤ/36 in J(ℚ) (pullbacks along maps of prime degree are injective, and 3φ₂^*(Q) = −φ₁^*(P₃)). The locus {Q ∈ F_w : 3Q = T} is irreducible of degree 9 over ℚ(w) and of genus 1. Its quotient by Q ↦ Q + T is the cube curve C: z³ = 25g(w), g = 890428w³ + 1234359w² + 336798w + 98415, whose Jacobian y² + y = x³ − 1 has rank 1. The points R₀ = (0, 135) and S = (−81/119, 2700/17) lift (the latter is the census curve 36.b); the locus is an étale triple cover of C, so the points of C(ℚ) that lift form a coset R₀ + H (an isogeny once a point over R₀ is the origin), and every R_k = R₀ + 4k(S − R₀) lifts. Then w(R_k) ≡ 0 modulo 11 and 37, where J(𝔽₁₁) ≅ ℤ/108 and J(𝔽₃₇) ≅ [36,36]; the largest group embedding in both is [36], so J(ℚ)_tors is exactly [36]. The G2-invariants at k = 0, 1 differ (family_36_split_certificate.log)", ["ThisSite"]),
    "40": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4 and §3.5) of E₁ = E₈(t) (torsion ℤ/8), t = (s² − 2s + 3)/(4s² + 4), with E₂ = E₁₀(−1/2) = 66c2 (torsion ℤ/10), along the isomorphism of 2-torsion that matches the rational points of order 2: 8t² − 8t + 1 = −2·□, and (u, y) = (−1/2, (2s² + 2)/(s² − 2s − 1)) is HLP's point on (8t² − 8t + 1)y² = (2u − 1)(4u² − 2u − 1). Up to a square C_s: y² = F(x²), with (x, y) ↦ (x², y) onto E₂ and (x, y) ↦ (1/x², y/x³) onto E₁, so J is isogenous over ℚ to E₁ × E₂. Over ℚ(s) the pullbacks D₈, D₁₀ of the points of order 8 and 10 satisfy 4D₈ = 5D₁₀, and D₈ + 2D₁₀ has order 40. Here #J(𝔽_p) is always divisible by 80, so the group structure is used: every 5- and 31-integral s ≡ 0 (mod 155) has the reductions of s = 0 at 5 and 31, where J(𝔽₅) ≅ ℤ/80 is cyclic and J(𝔽₃₁) ≅ (ℤ/40)², so J(ℚ)_tors is exactly [40]. The member s = 0 is the census curve 40.b; the G2-invariants of the members differ (family_40_split_certificate.log)", ["ThisSite", "HLP2000"]),
    "45": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4, §3.6) of E = E₉(−5) = 15810u1 (torsion ℤ/9) with the Kubert curves F_t = E₅(t) along a Galois-module isomorphism F_t[2] → E[2], over the curve X′ of pairs (t, ψ), 3-isogenous to HLP's y² = Δ₉(−5)t(t² − 11t − 1): X′ = EM: y² = x³ − 1153200x − 327701000 (conductor 13838400, rank 2), ψ given by a Tschirnhausen transformation with coefficients in ℚ(EM), C_R: y² = c₂F(c₁x² − 1, c₂x²). The maps (x, y) ↦ (1/x², y/x³), (x², y) onto E and F_t make J isogenous over ℚ to E × F_t and give ℤ/45 ⊂ J(ℚ). For R = (1 + 2k)P, P = (1209, −6727) (t = 27/640), the curve has the reduction of C_P at 7, where #J(𝔽₇) = 45, so J(ℚ)_tors is exactly [45]; the G2-invariants at P and 2P differ. The census curve 45.a is the member at (−310, 0) (≡ P mod 7) (family_45_split_certificate.log)", ["ThisSite", "HLP2000"]),
    "2.2.12": ("the (3,3)-gluings (Bröker–Howe–Lauter–Stevenhagen normal form) of E = 90c3 (torsion ℤ/12) with the partners F that have full rational 2-torsion. They are parametrised by the genus-1 curve D: s² = v⁴ − 4v³ + 6v² − 652v + 649, whose Jacobian y² = x³ + 9 has the point P = (3, 6) of infinite order. Explicit degree-3 maps make J isogenous over ℚ to E × F_v; pullback along the map onto E is injective (prime degree) and along the map onto F_v is injective on F_v(ℚ)[2], and the two images meet only in 3-torsion, so [2,2,12] ⊂ J(ℚ) (F_v inherits a rational point of order 3 from E, but no extra 3-torsion appears in J). For R_k = R₀ + 21kP (R₀ = 2P over v = 101/5), v(R_k) ≡ 101/5 modulo 13 and 83, where J(𝔽₁₃) ≅ [2,6,12] (2-primary part [2,2,4]) and J(𝔽₈₃) ≅ [2,2,2,1008] (3-primary part ℤ/9), so J(ℚ)_tors is exactly [2,2,12]; the G2-invariants at v = 101/5 and at v = 8567/629 (over 3P) differ (family_2_2_12_split_certificate.log)", ["ThisSite"]),
    "2.24": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4) of E₁ = 210e2 (torsion ℤ/2 × ℤ/8) with the Kubert curve E₂ = E_{2,6}(t) (torsion ℤ/2 × ℤ/6), along the bijection of their rational 2-torsion sending 4P₈ to 3P₆. Up to scaling the HLP sextic is C_t: y² = F(x²), with (x, y) ↦ (x², y) onto E₂ and (x, y) ↦ (1/x², y/x³) onto E₁, so J is isogenous over ℚ to E₁ × E₂. Over ℚ(t) the pullbacks of P₈, P₆ and of a 2-torsion point of E₁ mark [2,24]. Here J(𝔽_p) usually has 2-exponent ≥ 16 (over 𝔽_p every Kummer class is matched), so the group structure at three primes is used: every 11-, 13- and 41-integral t ≡ 24 (mod 5863) has J(𝔽₁₁) ≅ [4,48] (2-rank 2), J(𝔽₁₃) ≅ [2,2,48] and J(𝔽₄₁) ≅ [2,2,24,24] (2-exponent 8), so J(ℚ)_tors is exactly [2,24]; the G2-invariants of the members differ (family_2_24_split_certificate.log)", ["ThisSite", "HLP2000"]),
    "5.10": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4 and §3.5) of E₁ = E₁₀(t) with E₂ = E₁₀(u), u = (2t⁴ − 2t + 1)/(8t³ − 8t² + 1), along the isomorphism of 2-torsion that matches the rational points of order 2: (t, u) is the section 2σ of HLP's elliptic surface g(t)y² = g(u), g = (2u − 1)(4u² − 2u − 1), σ = (t, −1), zero section (t, 1), so g(t)g(u) is a square. Up to a square C_t: y² = F(x²), with (x, y) ↦ (x², y) onto E₂ and (x, y) ↦ (1/x², y/x³) onto E₁, so J is isogenous over ℚ to E₁ × E₂. Over ℚ(t) the pullbacks D, D′ of the points of order 10 satisfy 5D = 5D′ and 2D′ ∉ ⟨2D⟩, so [5,10] is marked. Here #J(𝔽_p) is always divisible by 100, so the group structure is used: every 7- and 13-integral t ≡ −1 (mod 91) has the reductions of t = −1 at 7 and 13, where J(𝔽₇) ≅ [10,10] and J(𝔽₁₃) ≅ [5,40], so J(ℚ)_tors is exactly [5,10]; the G2-invariants of the members differ (family_5_10_split_certificate.log)", ["ThisSite", "HLP2000"]),
    "2.30": ("the gain locus of the [30] family (the Howe–Leprévost–Poonen (2,2)-gluing of E₁ = 66c1 with E₂ = E₆(u), u = (33s² − 1)/(9 − 33s²)): by HLP 2000, Prop. 12, a half of (T₁, T₁′) (the rational 2-torsion points) glues to a new rational 2-torsion point of J exactly when (β₁ − β₂)(α₁ − α₂) is a square in ℚ(√33). That is the genus-1 curve X: (w₁ + w₂√33)² = c(s − a)(s − b), whose Jacobian 69696gl1 has rank 2; on X, J(ℚ)_tors ⊇ [2,30]. For R_k = T + 8kP on 69696gl1 (P = (385, 7623), T = (22, 0) over s = 3/11), s(R_k) ≡ 3 (mod 5), where J(𝔽₅) ≅ [2,30], so J(ℚ)_tors is exactly [2,30]; the G2-invariants at k = 0, ±1 differ. The census curve 2.30.a is the member s = 3/11 (family_2_30_split_certificate.log)", ["ThisSite", "HLP2000"]),
    "60": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4, §3.5, equation (3) at t = 1/3) of E = E₁₂(1/3) = 90c3 (torsion ℤ/12) with the Kubert curves F_t = E₁₀(t), over HLP's curve −(5/27)y² = (2t − 1)(4t² − 2t − 1) = EM: y² = x³ − 300x − 1375 (900e1, rank 1), with ψ given by a Tschirnhausen transformation with coefficients in ℚ(EM) and C_R: y² = c₂F(c₁x² − 1, c₂x²). The maps (x, y) ↦ (1/x², y/x³), (x², y) onto E and F_t make J isogenous over ℚ to E × F_t; the pullbacks of the points of order 12 and 10 generate (ℤ/12 × ℤ/10)/⟨(6,5)⟩ = ℤ/60. For R = T + 80kP (T = (−5, 0), t = 2/3, P = (−10, −25)) the curve has the reductions of C_T at 7 and 13, with J(𝔽₇) = ℤ/120 (cyclic 2-part) and J(𝔽₁₃) = [4,60] (2-primary exponent 4), so J(ℚ)_tors is exactly [60]; the G2-invariants at T and 2P differ. The census curve 60.a is the member T (family_60_split_certificate.log)", ["ThisSite", "HLP2000"]),
    "2.2.2.8": ("bielliptic curves with six rational Weierstrass points and the quotient E = 210e2 (torsion ℤ/2 × ℤ/8) fixed (the Howe–Leprévost–Poonen (2,2)-gluing, HLP 2000, of E and E₂(m), with full gain): C_m: y² = −m(m − 1)(175m − 256)(x² − r₁²)(x² − r₂²)(x² − r₃²), r₁ = m² − 256/175, r₂ = m² − 2m + 256/175, r₃ = −m² + 512m/175 − 256/175 (the lines through (1 : 1 : 1) on the conic r₃² − r₁² = (256/175)(r₂² − r₁²)); (x, y) ↦ (μx² + k, μy/s) maps C_m onto E: Y² = (u + 36)(u − 31/4)(u − 28) and (x, y) ↦ (1/x², y/x³) onto E₂(m), so J is isogenous over ℚ to E × E₂(m). Over ℚ(m), J[2] is rational and the pullback of the point (4, −62) of order 8 has order 8, so [2,2,2,8] is marked. E₂(m) has the same 2-Kummer images as E, so it contains ℤ/2 × ℤ/4 and #J(𝔽_p) is always divisible by 128; the group structure is used instead: every 11- and 13-integral m ≡ 8/5 (mod 143) has the reductions of m = 8/5 (the census curve 2.2.2.8.b, with E₂ = 21a1) at 11 and 13, where J(𝔽₁₁) ≅ [2,2,2,16] (no odd part) and J(𝔽₁₃) ≅ [2,2,8,8] (2-primary exponent 8), so J(ℚ)_tors is exactly [2,2,2,8]; the G2-invariants of the members differ (family_2_2_2_8_split_certificate.log)", ["ThisSite"]),
    "2.2.4.4": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4) of E₁ = E_{2,4}(t) with E₂ = E_{2,4}(u) along the identity on the labelled roots of 2-torsion (special root first), on the locus where the Kummer images of the rational torsion agree completely: tu, (t + 1/4)(u + 1/4) and (t − 1/4)(u − 1/4) are squares. Over the t-line its fibre is the genus-1 curve u = ta², u + 1/4 = (t + 1/4)b², u − 1/4 = (t − 1/4)c²; with origin (1, 1, 1) the point R = (−1, 1, 1) has infinite order, and 2R gives u = (t⁹/9 + t⁷/12 + 5t⁵/384 − t³/1024 + t/65536)/(t⁸ − t⁶/4 + 5t⁴/384 + t²/3072 + 1/589824). Up to a square C_t: y² = F(x²), with (x, y) ↦ (x², y) onto E₂ and (x, y) ↦ (1/x², y/x³) onto E₁, so J is isogenous over ℚ to E₁ × E₂. Over ℚ(t) J[2] is rational, the pullback D₄ of the point of order 4 has order 4, and the gain G₄ = pullback of a half of P₁ plus pullback of a half of P₂, computed over ℚ(t)(√(2(4t + 1)), √(2(1 − 4t))), has coefficients in ℚ(t), order 4 and 2G₄ = D₄ + D₄′; together they generate [2,2,4,4] (64 elements at t = 6). Every 13- and 19-integral t ≡ 6 (mod 247) has the reductions of t = 6 at 13 and 19, where J(𝔽₁₃) ≅ [2,2,8,8] and J(𝔽₁₉) ≅ [2,2,12,12], so J(ℚ)_tors is exactly [2,2,4,4]. The census curve 2.2.4.4.b is the gluing at the locus point (t, u) = (15/4, 135/484) (not on this section); the G2-invariants of the members differ (family_2_2_4_4_split_certificate.log)", ["ThisSite"]),
    "2.2.16": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4) of E₁ = E_{2,4}(t) with E₂ = 210e2 (torsion ℤ/2 × ℤ/8) along the identity on the labelled 2-torsion (special points matched), C_t: y² = −(28t − 25)(100t − 7)(324x² − (4t − 1)²)(1024x² − (4t + 1)²)(175x² − 4t), with (x, y) ↦ (x², y) onto E₂ and (x, y) ↦ (1/x², y/x³) onto E₁(t), so J is isogenous over ℚ to E₁ × E₂; [2,2,8] is marked over ℚ(t). On the conic t + 1/4 = 5c², t − 1/4 = 30e², parametrised by c = (12n² − 6n + 2)/(30n² − 5), the Kummer class of the point of order 4 of E₁ equals that of P + (−36, 18), P = (244, 3658) of order 8 on E₂ (the [2,2,2,16] construction without its third condition), and the sum of the pullbacks of their halves, computed over ℚ(√10, √−15)(n), has coefficients in ℚ(n) and order 16, so [2,2,16] is marked over ℚ(n). Here #J(𝔽_p) is always divisible by 128, so the group structure is used instead: every 13- and 19-integral n ≡ 83 (mod 247) has J(𝔽₁₃) ≅ [2,8,16] and J(𝔽₁₉) ≅ [2,2,2,48], so J(ℚ)_tors is exactly [2,2,16]; the G2-invariants of the members differ. The census curve 2.2.16.a is the member n = 2/3 (t = 11/20), in the class (family_2_2_16_split_certificate.log)", ["ThisSite"]),
    "2.4.8": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4) of E₁ = 210e2 (torsion ℤ/2 × ℤ/8) with the Kubert curve E₂ = E_{2,8}(t), along a bijection of their rational 2-torsion matching the points 4P₈ (the other bijections give [8,8]). Up to scaling the HLP sextic is C_t: y² = F(x²), with (x, y) ↦ (x², y) onto E₂ and (x, y) ↦ (1/x², y/x³) onto E₁, so J is isogenous over ℚ to E₁ × E₂. Over ℚ(t) the pullbacks of the two points of order 8 (glued along 4P₈) give [4,8], and the pullback of another 2-torsion point of E₁ completes [2,4,8]. Here #J(𝔽_p) is always divisible by 256, so the group structure is used: every 23- and 41-integral t ≡ 3 (mod 943) has J(𝔽₂₃) ≅ [2,2,4,32] and J(𝔽₄₁) ≅ [8,8,24] (2-exponent 8), so J(ℚ)_tors is exactly [2,4,8]; the G2-invariants of the members differ (family_2_4_8_split_certificate.log)", ["ThisSite", "HLP2000"]),
    "2.6.6": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4 and §3.7) of E₁ = E_{2,6}(t) with E₂ = E_{2,6}(u) along the identity on the 2-torsion points labelled as in HLP Table 5, with t = 3 + (u − 3)y² and (y, z) the section 2σ of HLP's system (6), ((u − 3)y² + 6)((u − 3)y² − 2) = (u + 3)(u − 5)z², origin (1, 1), σ = (−1, 1): y = (−u⁴ + 12u³ − 126u² + 348u + 279)/(3u⁴ − 20u³ − 54u² + 540u − 981). Then (t − 3)(u − 3) and (t + 3)(t − 5)(u + 3)(u − 5) are squares, so a half of (T₁, T₁′) gives a new rational point of order 2 (HLP Prop. 12). Up to a square C_u: y² = F(x²), with (x, y) ↦ (x², y) onto E₂ and (x, y) ↦ (1/x², y/x³) onto E₁, so J is isogenous over ℚ to E₁ × E₂. Over ℚ(u) the sextic has four rational roots ((ℤ/2)³) and the pullbacks of the points of order 3 give (ℤ/3)², so [2,6,6] is marked. Here #J(𝔽_p) is always divisible by 144, so the group structure is used: every 11- and 17-integral u ≡ 4 (mod 187) has the reductions of u = 4 at 11 and 17, where J(𝔽₁₁) ≅ [2,2,6,6] and J(𝔽₁₇) ≅ [2,6,24], so J(ℚ)_tors is exactly [2,6,6]; the G2-invariants of the members differ (family_2_6_6_split_certificate.log)", ["ThisSite", "HLP2000"]),
    "3.24": ("the gain locus of the [3,12] family (the Howe–Leprévost–Poonen (2,2)-gluing of E₁ = 90c3 with E₂ = E₆(u), u = (−15s² − 1)/(9 + 15s²)): by HLP 2000, Prop. 12, a half of (P₄, T′) (P₄ of order 4 on E₁, T′ the rational 2-torsion point of E₂) glues to a rational point of J exactly when (β₁ − β₂)(x(P₄) − α₂) is a square in ℚ(√−15). That is the genus-1 curve X: (w₁ + w₂√−15)² = c(s − a)(s − b), whose Jacobian 4800cb1 has rank 1; on X the gained point has order 8 and J(ℚ)_tors ⊇ [3,24]. For R_k = T + 4kP on 4800cb1 (P = (273/16, 5025/64), T = (3, 0) over s = −1), s(R_k) ≡ −1 (mod 7), where J(𝔽₇) ≅ [3,24], so J(ℚ)_tors is exactly [3,24]; the G2-invariants at k = 0, ±1 differ. The census curve 3.24.a is the member s = −1 (family_3_24_split_certificate.log)", ["ThisSite", "HLP2000"]),
    "6.12": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4 and §3.5) of E₁ = E₁₂(t) with E₂ = E₁₂(u) along the isomorphism of 2-torsion that matches the rational points of order 2, where (t, u) is the section 2σ of HLP's elliptic surface q(t)y² = q(u), q = (2u² − 2u + 1)(6u² − 6u + 1), σ = (t, −1), zero section (t, 1) (u of degree 9 in t; u = t and u = 1 − t give E₂ ≅ E₁). Up to a square C_t: y² = F(x²), with (x, y) ↦ (x², y) onto E₂ and (x, y) ↦ (1/x², y/x³) onto E₁, so J is isogenous over ℚ to E₁ × E₂. Over ℚ(t) the pullbacks D, D′ of the points of order 12 satisfy 6D = 6D′, and D′ − D has order 6 and meets ⟨D⟩ trivially, so [6,12] is marked. Here #J(𝔽_p) is always divisible by 144, so the group structure is used: every 7- and 17-integral t ≡ 3 (mod 119) has the reductions of t = 3 at 7 and 17, where J(𝔽₇) ≅ [12,12] and J(𝔽₁₇) ≅ [6,48], so J(ℚ)_tors is exactly [6,12]; the G2-invariants of the members differ (family_6_12_split_certificate.log)", ["ThisSite", "HLP2000"]),
    "2.2.24": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4, §3.7) of E = E_{2,6}(241/81) (conductor 825330) with the Kubert curves F_u = E_{2,8}(u) along ψ(T₁) = T₂′, ψ(T₂) = T₃′, ψ(T₃) = T₁′ (HLP Table 5), C_u: y² = c₂F(kx² − 1, c₂x²) over ℚ(u) (F(X, Z) = Z³f(X/Z), φ the quadratic with φ(x(T_i)) = x(T′_ψ(i))). The maps (x, y) ↦ (1/x², y/x³), (x², y) onto E and F_u make J isogenous over ℚ to E × F_u, and [2,24] is marked over ℚ(u). On HLP's gain curve D: s² = −41(8u² − 1)(8u² + 8u + 1) (Jacobian y² = x³ − 1681x, rank 2) two roots U₂, U₃ of the cubic in x² become squares, giving a new rational 2-torsion class: [2,2,24]. For R = R₀ + 120kP (u(R₀) = 1/3, P = (−9, −120)) u(R) ≡ 1/3 modulo 13 and 47, where J(𝔽₁₃) = [2,2,48] and J(𝔽₄₇) = [2,2,24,24], so J(ℚ)_tors is exactly [2,2,24]; the G2-invariants at u = 1/3 and u = 5/27 differ. The member u = 1/3 is the census curve 2.2.24.a (family_2_2_24_split_certificate.log)", ["ThisSite", "HLP2000"]),
    "2.48": ("the gain locus of the [2,24] family (the Howe–Leprévost–Poonen (2,2)-gluing of E₁ = 210e2 with E₂ = E_{2,6}(t)): by HLP 2000, Prop. 12, a half of (P₈ + T, T₃′) glues to a rational point of J exactly when 6(t − 5)(t + 3) and 15(t − 1)(t − 9) are both squares. That is the genus-1 curve X whose Jacobian 4800c1 has rank 1; on X the gained point has order 16 and J(ℚ)_tors ⊇ [2,48]. For R_k = T′ + 8kP on 4800c1 (P = (13, −56), T′ = (−3, 0) over t = 21), t(R_k) ≡ 21 (mod 143), where J(𝔽₁₁) ≅ [4,48] and J(𝔽₁₃) ≅ [2,2,48], so J(ℚ)_tors is exactly [2,48]; the G2-invariants at k = 0, ±1 differ. The census curve 2.48.a is the member t = 21 (family_2_48_split_certificate.log)", ["ThisSite", "HLP2000"]),
    "2.2.4.8": ("the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4 and §3.7) of E₁ = E_{2,8}(t) with E₂ = E_{2,8}(u) along the identity on the 2-torsion points labelled as in HLP Table 5, where (t, u) is the section 2σ of HLP's elliptic surface (5), X(t)y² = X(u), X = (8u² − 1)(8u² + 8u + 1), σ = (t, −1), zero section (t, 1) (u of degree 9 in t), so a half of (T₂, T₂′) gives a new rational point of order 2 (HLP Prop. 12). Up to a square C_t: y² = F(x²), with (x, y) ↦ (x², y) onto E₂ and (x, y) ↦ (1/x², y/x³) onto E₁, so J is isogenous over ℚ to E₁ × E₂. Over ℚ(t) the sextic splits into linear factors (J[2] rational), and with the pullbacks of the points of order 8 it generates [2,2,4,8] (128 elements at t = 4). Here #J(𝔽_p) is always divisible by 256, so the group structure is used: every 13- and 41-integral t ≡ 4 (mod 533) has the reductions of t = 4 at 13 and 41, where J(𝔽₁₃) ≅ [2,2,8,8] and J(𝔽₄₁) ≅ [2,2,4,96], so J(ℚ)_tors is exactly [2,2,4,8]; the G2-invariants of the members differ (family_2_2_4_8_split_certificate.log)", ["ThisSite", "HLP2000"]),
    # split [48] from Howe 2015 (2026-10-19, torsion_jac notes/hlpEC_48_2026_10_19.md)
    "48": ("Howe 2015, Theorems 3.1 and 3.2: the Howe–Leprévost–Poonen (2,2)-gluing (HLP 2000, Prop. 4) of the fixed curve F = 42a1: y² = x³ − 31x² + 256x (Q = (32, 96) of order 8) with E_s: y² = x(x² + a_s x + b_s) (P of order 6), Howe's C^s₂₄: d y² = x⁶ + c₄x⁴ + c₂x² + c₀; (x, y) ↦ (x², y) and (x, y) ↦ (1/x², y/x³) map it onto F and E_s, so J is isogenous over ℚ to E_s × F, and the image of (2P, Q) has order 24 over ℚ(s). On Howe's curve D: w² = z³ + 14z² + 196z (9408q1, rank 2), s = −21[(z² + 196)(z² + 56z + 196) + 32(z + 14)(z − 14)w]/(z⁴ − 896z³ − 24696z² − 175616z + 38416), the identity A(B − 32) = ℓ²n² in ℚ(√−7)(D) and HLP Prop. 12 give a rational point of order 16 whose double is the image of (3P, Q), so ℤ/48 ⊂ J(ℚ). For R_k = (1 + 8k)P₂, P₂ = (7, −49), s(R_k) ≡ 3 (mod 5), where J(𝔽₅) = ℤ/48, so J(ℚ)_tors is exactly [48]; the G2-invariants at s = 3 and s = 21/31 differ. The members over P₁, P₂, P₃ are Howe's Corollary 3.5 curves; the census curve 48.a is not a member (its Jacobian has no factor 42a1) (family_48_split_certificate.log)", ["ThisSite", "Howe2015", "HLP2000"]),
    "4.16": (
        "For every s ∈ ℚ, put t = −[3(3s² − 10s + 5)² + (3s² − 5)²]/[4(3s² − 5)²] and D = 256t² + 47t + 16. "
        "The curve y² = D(16x² + 9t)(175x² − 9(4t − 1)²)(9x² + (4t + 1)²) is smooth of genus 2, "
        "its Jacobian splits over ℚ, and its rational torsion is exactly [4,16]. "
        "It is the HLP (2,2)-gluing of E_t = [1, −(t² − 1/16), −(t² − 1/16), 0, 0] and "
        "F = [47/42, 5/49, 5/49, 0, 0], with exact elliptic torsion [2,4] and [2,8]. "
        "Their torsion Kummer images intersect in precisely the identity and (−15, −6, 10), "
        "forcing Jacobian torsion order 64; the matching class gives an order-16 point and group [4,16]. "
        "The nonconstant elliptic quotient j-invariant proves infinitely many geometric isomorphism classes. "
        "The member s = 1 (t = −1) is the census curve 4.16.a. "
        "No congruence restrictions or exceptional thin set are needed "
        "(complete proof and family_416_split_certificate.log, 2026-10-20).",
        ["Split4162026", "HLP2000"],
    ),
}
_SPLIT_OPEN_NOTES = {
    "54": ("The case split over ℚ remains open. It is equivalent to finding geometrically nonisogenous "
           "elliptic curves E and F over ℚ with torsion [9] and [6], a Galois-equivariant anti-isometry "
           "E[3] → F[3] and a fixed sign δ = ±1 such that #E(𝔽ₚ) ≡ 3δ #F(𝔽ₚ) (mod 27) at every common "
           "good prime p > 3. No pair has both parameter heights at most 25,000 in the proof’s models."),
    # split [11] (2026-10-19, torsion_jac notes/split11_2026_10_19.md)
    "11": "a single curve is known, 11.b (BNSS2026): the (2,2)-gluing of an elliptic curve E over ℚ(√11) with a point of order 11 to its Galois conjugate E^σ. The gluing needs E[2] ≅ E^σ[2] over the quadratic field, which is not automatic. The curves E over quadratic fields with a point of order 11 are parametrised by s ∈ ℚ (via X₁(11)), and the s for which E[2] ≅ E^σ[2] are the images of the rational points of a curve Y of genus at least 8 (a degree-6 cover of the s-line whose reductions modulo 101, 103 and 107 are absolutely irreducible of genus 8). So this construction gives only finitely many curves; to height 400 in s the only one is 11.b (split_11_remark.log; a remark, not a certificate)",
    # necessary conditions for the open split-over-Q groups (2026-11-15, proofs/qsplit-necessary-conditions.html)
    "25": "necessary conditions, not an exclusion: if a genus-2 Jacobian J/ℚ split over ℚ has torsion [25], its complementary elliptic curves have torsion ℤ/5 and are semistable. At 5 both are good with 5 and 10 points, or both are split multiplicative. 66 divides both conductors, or 210 divides both. Relying on the completeness of Cremona's tables below 500,000, both conductors are at least 8778 and one is at least 500,000, so the conductor of J is at least 4,389,000,000",
    "32": "no example or exclusion is known. An abelian surface isogenous over ℚ to the square of an elliptic curve has no rational point of order 32. For a genus-2 Jacobian split over ℚ with torsion [32], the complementary curves are never isogenous over ℚ: either their torsion is ℤ/8 and ℤ/4, with 2-part of the gluing degree 4 and different j-invariants, or it is ℤ/8 and ℤ/8, with 16 dividing the gluing degree and no isogeny over ℚ̄",
    "2.28": "necessary condition, not an exclusion: if a genus-2 Jacobian J/ℚ split over ℚ has torsion [2,28], its complementary elliptic curves have torsion ℤ/7 and ℤ/2×ℤ/4 and are glued in degree prime to 14. Both have split multiplicative reduction at 3 and 5, so 225 divides the conductor of J. This uses that J is a Jacobian (gluing degree at least 2): the product 26b1 × 15a1 with the product polarization has torsion [2,28] but conductor 390, and 26b1 has good reduction at 3 and 5",
    "2.2.20": "no example or exclusion is known. If a genus-2 Jacobian J/ℚ split over ℚ has torsion [2,2,20], its complementary elliptic curves have torsion ℤ/10 and ℤ/2×ℤ/4 and are glued in odd degree prime to 5 (hence at least 3). No further restriction is proved",
    "2.2.2.12": "necessary condition, not an exclusion: if a genus-2 Jacobian J/ℚ split over ℚ has torsion [2,2,2,12], its complementary elliptic curves have torsion ℤ/2×ℤ/6 and ℤ/2×ℤ/4 and are glued in degree prime to 6. Both have multiplicative reduction at 2, 3, 5, 7, 11 and 13, so 30030² = 901800900 divides the conductor of J. For a product with the product polarization this fails: 30a2 × 15a1 has torsion [2,2,2,12] and conductor 450",
    "7.7": "HLP 2000, Table 1: a single curve (parameter space ℙ⁰)",
    "63": "HLP 2000, Table 1: a single curve (parameter space ℙ⁰)",
}

# Finite classes (grade 'finite'): key -> (census ids of all curves of the class with this group, note, sources, proof URL).
# The list is complete by the cited proof; build.py refuses to build if the census has another curve with the
# group on that side.
_SIMPLE_FINITE = {}
_SPLIT_FINITE = {
    # geometrically split [19] (2026-11-27, proofs/geometric-19-unique.html)
    "19": (
        ["19.b"],
        "exactly one curve up to ℚ-isomorphism: census curve 19.b, the modular curve X₁(13). "
        "A genus-2 Jacobian split over ℚ has no rational point of order 19, by Mazur's theorem applied to an elliptic "
        "subvariety and its elliptic quotient (proofs/qsplit-prime-obstruction.html). A genus-2 curve over ℚ whose "
        "Jacobian is geometrically split and has a rational point of order 19 is ℚ-isomorphic to X₁(13) "
        "(proofs/geometric-19-unique.html)",
        ["Geometric19Unique", "QSplitPrimeObstruction"],
        "proofs/geometric-19-unique.html",
    ),
}


def _p_part(inv, p):
    """Exponents of p in the invariant factors, sorted decreasingly (the partition of the p-part)."""
    out = []
    for n in inv:
        e = 0
        while n % p == 0:
            n //= p; e += 1
        if e:
            out.append(e)
    return sorted(out, reverse=True)


def is_subgroup(g, h) -> bool:
    """Does the finite abelian group with invariant factors g embed in the one with invariant factors h?
    (For each prime p the partition of the p-part of g must be dominated term by term by that of h.)"""
    primes = set()
    for n in list(g) + list(h):
        d = 2
        while d * d <= n:
            if n % d == 0:
                primes.add(d)
                while n % d == 0:
                    n //= d
            d += 1
        if n > 1:
            primes.add(n)
    for p in primes:
        a, b = _p_part(g, p), _p_part(h, p)
        if len(a) > len(b) or any(a[i] > b[i] for i in range(len(a))):
            return False
    return True


# Separate refinements of the combined geometrically split column.
_SPLIT_BY_CLASS = {
    "4.4": {
        "gsplit": {
            "grade": "exact",
            "note": "Infinitely many geometrically distinct genus-2 curves have exact torsion [4,4] in this class. "
                    "The construction glues an elliptic curve over a quadratic field to its conjugate using the conic 4m² + n² = 5.",
            "sources": ["Gsplit442026"],
            "proof_url": SOURCES["Gsplit442026"]["url"],
        },
    },
}


def _direct_record(side: str, key: str):
    if side == "simple":
        if key in _SIMPLE_EXACT:
            fam, src = _SIMPLE_EXACT[key]
            return {"grade": "exact", "sources": src, "note": fam}
        if key in _SIMPLE_FAMILY:
            fam, src = _SIMPLE_FAMILY[key]
            return {"grade": "family", "sources": src, "note": fam}
        return None
    if side == "split":
        if key in _SPLIT_EXACT:
            fam, src = _SPLIT_EXACT[key]
            return {"grade": "exact", "sources": src, "note": fam}
        if key in _SPLIT_FAMILY:
            return {"grade": "family", "sources": ["HLP2000"],
                    "note": f"HLP 2000, Theorem 1: a family of genus-2 curves over ℚ with split Jacobians whose torsion contains the group, parametrised by the rational points of a non-empty open subset of a {_SPLIT_FAMILY[key]}"}
        if key in _SPLIT_FAMILY_OTHER:
            fam, src = _SPLIT_FAMILY_OTHER[key]
            return {"grade": "family", "sources": src, "note": fam}
        return None
    raise ValueError(side)


def _recorded_keys(side: str):
    if side == "simple":
        return list(_SIMPLE_EXACT) + list(_SIMPLE_FAMILY)
    return list(_SPLIT_EXACT) + list(_SPLIT_FAMILY) + list(_SPLIT_FAMILY_OTHER)


def infinite_record(side: str, key: str) -> dict:
    """The ∞ answer for a group key on a side ('simple' or 'split').  A group without a record of its
    own inherits the grade 'family' from any recorded group containing it as a subgroup (a family with
    torsion containing H ⊇ G is a family with torsion containing G)."""
    from common import key_to_group, group_bracket
    exclusions = exclusions_record(key)
    if side == "split" and "qsplit" in exclusions and "gsplit" in exclusions:
        exclusion = exclusions["gsplit"]
        note, sources = exclusion["reason"], exclusion["sources"]
        if exclusion["sources"][0] in QSIMPLE_ONLY:
            # the proof covers only the ℚ-simple class; the split-over-ℚ class has its own exclusion
            note = exclusions["qsplit"]["reason"] + " " + note
            sources = sources + [k for k in exclusions["qsplit"]["sources"] if k not in sources]
        return {"grade": "impossible", "sources": sources,
                "note": note, "proof_url": exclusion["proof_url"],
                "inherited_from": None}
    rec = _direct_record(side, key)
    g = key_to_group(key)
    parents = [k for k in _recorded_keys(side) if k != key and is_subgroup(g, key_to_group(k))]
    finite = (_SIMPLE_FINITE if side == "simple" else _SPLIT_FINITE).get(key)
    if finite:
        if rec or parents:
            raise ValueError(f"{side} {key}: a finite class cannot have a recorded family")
        ids, note, sources, proof_url = finite
        return {"grade": "finite", "count": len(ids), "curves": list(ids), "sources": sources,
                "note": note, "proof_url": proof_url, "inherited_from": None}
    if rec:
        if side == "split" and key in _SPLIT_BY_CLASS:
            rec["by_class"] = _SPLIT_BY_CLASS[key]
        rec["inherited_from"] = None
        return rec
    if parents:
        # prefer an exact parent, then the smallest one
        parents.sort(key=lambda k: (0 if _direct_record(side, k)["grade"] == "exact" else 1, len(key_to_group(k)), key_to_group(k)))
        h = parents[0]
        prec = _direct_record(side, h)
        return {"grade": "family", "sources": prec["sources"],
                "note": f"inherited: the group is a subgroup of {group_bracket(key_to_group(h))}, for which a family with torsion containing it is recorded"
                        + (" with exact torsion" if prec["grade"] == "exact" else "") + " (see that group)",
                "inherited_from": h}
    notes = _SIMPLE_OPEN_NOTES if side == "simple" else _SPLIT_OPEN_NOTES
    if key in notes:
        if side == "split" and key == "11":
            src = ["BNSS2026", "ThisSite"]
        elif side == "split" and key == "54":
            src = ["GeometricPrimary3"]
        elif side == "split" and key in QSPLIT_CONDITION_KEYS:
            src = ["QSplitConditions"]
        elif side == "simple" and key == "2.22":
            src = ["BNSS2026", RECORD, "Sutherland2026pc"]
        else:
            src = ["BNSS2026", RECORD] if key in ("31", "2.22", "2.2.20") else ([RECORD] if side == "simple" else ["HLP2000"])
        return {"grade": "open", "sources": src, "note": notes[key], "inherited_from": None}
    return {"grade": "open", "sources": [], "note": "", "inherited_from": None}


GRADE_LABEL = {"exact": "∞", "family": "∞ ⊇", "open": "?", "finite": "= n", "impossible": "∅"}
GRADE_TEXT = {
    "exact": "infinitely many, with this exact torsion group (certified)",
    "family": "a positive-dimensional family with torsion containing the group is proven; exactness for infinitely many members is open",
    "open": "no positive-dimensional family is recorded (this is not a claim that none exists)",
    "finite": "proved finite: every curve in this class with the torsion group is in the census; the label is their number",
    "impossible": "proved impossible: no Jacobian in this class has the torsion group",
}
