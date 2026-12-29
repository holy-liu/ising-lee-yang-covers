import Init

/- Algebra from PairedBranches.md, over a general ring. -/
namespace PairedBranches
open Lean.Grind
variable {R : Type} [CommRing R]

-- Exchange of the two spots of a rung requires equal single-site means.
theorem opposite (a b c d : R) (h : a+b-c-d=a-b+c-d) :
    2*(b-c)=0 ∧ 4*b=(a+b+c+d)-(a-b-c+d) := by
  constructor <;> grind

-- Products on a pair of copies, with s± and t± twice p and q.
theorem paired (a b c d : R) :
    (a+b)*(c+d)+(a-b)*(c-d)=2*(a*c+b*d) := by grind

-- Swapping the layers leaves each diagonal moment invariant and
-- interchanges the two off-diagonal moments.
theorem q_insert (aa ab ba bb : R) (h : aa=bb) (k : ab=ba) :
    aa-ab-ba+bb=2*(aa-ab) := by grind

-- At an occupied vertex, only one of the two signs of disagreement
-- needs to be recorded, then summed over both possibilities.
theorem q_parity (k : Nat) :
    (1:R)^k+(-1:R)^k=if k%2=0 then 2 else 0 := by
  have aux (n : Nat) : (-1:R)^(2*n)=1 := by
    induction n with
    | zero => rw [Nat.mul_zero,Semiring.pow_zero]
    | succ n ih =>
      rw [Nat.mul_succ, Semiring.pow_succ, Semiring.pow_succ, ih]
      grind
  have e' := aux (k/2)
  rw [Semiring.one_pow]
  split
  · have a : 2*(k/2) = k := by omega
    rw [← a,e']; grind
  · have a : k = 2*(k/2)+1 := by omega
    rw [a,Semiring.pow_succ,e']; grind

-- Identifying terminals. d is the same-copy correlation and c the
-- other-copy correlation. i and j are the two reciprocal denominators.
theorem identify (u v d c i j : R)
    (hi : (1+d)*i=1) (hj : (1+c)*j=1) :
    (u+v)*j-(u+v)*i=(u+v)*(d-c)*i*j := by
  calc
    _ = (u+v)*(d-c)*i*j+(u+v)*(i*((1+c)*j-1)-j*((1+d)*i-1)) := by grind
    _ = _ := by rw [hi,hj]; grind

theorem comparison (nn : R → Prop) (add : ∀ a b, nn a → nn b → nn (a+b))
    (mul : ∀ a b, nn a → nn b → nn (a*b))
    {u v d c i j : R} (hi : (1+d)*i=1) (hj : (1+c)*j=1)
    (hu : nn u) (hv : nn v) (hd : nn (d-c)) (ha : nn i) (hb : nn j) :
    nn ((u+v)*j-(u+v)*i) := by
  rw [identify _ _ _ _ _ _ hi hj]
  exact mul _ _ (mul _ _ (mul _ _ (add _ _ hu hv) hd) ha) hb

#print axioms opposite
#print axioms paired
#print axioms q_insert
#print axioms q_parity
#print axioms identify
#print axioms comparison
end PairedBranches
