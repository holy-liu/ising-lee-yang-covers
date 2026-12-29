import Init

/-! Boolean and cone lemmas for TwoTargets.md. Each contact with a boundary
    spin contributes s-t or r-t. The total number of contacts is odd. -/
namespace TwoTargets
open Lean.Grind
variable {R : Type} [CommRing R]

theorem square (s t : R) (hs : s*s=1) (ht : t*t=1) :
    (s-t)^2=2*(1-s*t) := by grind

theorem contact (s t : R) (hs : s*s=1) (ht : t*t=1) :
    (s-t)*(s-t)=(-2*t)*(s-t) := by grind

theorem reducePower (s t : R) (hs : s*s=1) (ht : t*t=1) (n : Nat) :
    (s-t)^(n+1)=(-2*t)^n*(s-t) := by
  induction n with
  | zero => simp [Lean.Grind.Semiring.pow_zero, Lean.Grind.Semiring.pow_succ]
  | succ n ih =>
    rw [Lean.Grind.Semiring.pow_succ (s-t) (n+1), ih,
        Lean.Grind.Semiring.pow_succ (-2*t) n]
    have h := contact s t hs ht
    grind

theorem pair (s r t : R) (ht : t*t=1) :
    -t*(s-t)*(r-t)=(s-t)+(r-t)+(1-s*r)*t := by grind

theorem priority (s r t : R) (ht : t*t=1) :
    (s-t)*(1-r*t)=(s-t)+(r-t)+(1-s*r)*t := by grind

theorem twoSigns (s r t : R) (hs : s*s=1) (hr : r*r=1) (ht : t*t=1) :
    (s-t)*(r-t)^2=2*((s-t)+(r-t)+(1-s*r)*t) ∧
    (s-t)^2*(r-t)=2*((s-t)+(r-t)+(1-s*r)*t) := by
  rw [square _ _ hr ht,square _ _ hs ht]
  grind

theorem transfer (nn : R → Prop)
    (add : ∀ a b, nn a → nn b → nn (a+b))
    (mul : ∀ a b, nn a → nn b → nn (a*b))
    {a b c v : R}
    (ha : nn (a-c)) (hb : nn (b-c)) (hc : nn c) (hv : nn (1-v)) :
    nn (a+b-(1+v)*c) := by
  have h : a+b-(1+v)*c = (a-c)+(b-c)+(1-v)*c := by grind
  rw [h]
  exact add _ _ (add _ _ ha hb) (mul _ _ hv hc)

#print axioms square
#print axioms contact
#print axioms reducePower
#print axioms pair
#print axioms priority
#print axioms twoSigns
#print axioms transfer
end TwoTargets
