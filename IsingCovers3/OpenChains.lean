import FourPorts
/- Algebra, coefficient-cone propagation and contact-count checks for
   OpenChains.md. No finite cover is encoded in the numeric bound. -/
namespace OpenChains
open Lean.Grind FourPorts

variable {R : Type} [CommRing R]

theorem openLoop (T : Mat R) (i : Bool) :
    total T*T i i - col T i * row T i = d T := by
  cases i <;> simp [total,row,col,d,a,b] <;> grind

theorem extendRight (T : Mat R) (i j : Bool) :
    row T i * T j j - T i j * row T j =
      if i == j then 0 else d T := by
  cases i <;> cases j <;> simp [row,d,a,b] <;> grind

theorem extendLeft (T : Mat R) (i j : Bool) :
    T i i * col T j - col T i * T i j =
      if i == j then 0 else d T := by
  cases i <;> cases j <;> simp [col,d,a,b] <;> grind

-- x is the earlier value and y the later value. The normalizing
-- partition in r and h is that of the later graph.
theorem step (y x e r h c t : R)
    (hpart : r = 1 + h*c) (hspin : r*x = y+h*(e*c-t)) :
    y-x = h*(t+c*(x-e)) := by grind

theorem coneStep (nn : R → Prop) (hadd : ∀ a b, nn a → nn b → nn (a+b))
    (hmul : ∀ a b, nn a → nn b → nn (a*b))
    {y x e r h c t : R}
    (hpart : r = 1 + h*c) (hspin : r*x = y+h*(e*c-t))
    (hh : nn h) (ht : nn t) (hc : nn c) (he : nn (x-e)) :
    nn (y-x) ∧ nn (r-1) := by
  constructor
  · rw [step y x e r h c t hpart hspin]
    exact hmul _ _ hh (hadd _ _ ht (hmul _ _ hc he))
  · have heq : r-1 = h*c := by grind
    rw [heq]
    exact hmul _ _ hh hc

theorem telescope (nn : R → Prop) (hadd : ∀ a b, nn a → nn b → nn (a+b))
    (hz : nn 0) (v : Nat → R) (n : Nat)
    (hs : ∀ i, i < n → nn (v (i+1)-v i)) : nn (v n-v 0) := by
  induction n with
  | zero =>
    have e : v 0-v 0 = 0 := by grind
    rw [e]
    exact hz
  | succ n ih =>
    have e : v (n+1)-v 0 = (v (n+1)-v n)+(v n-v 0) := by grind
    rw [e]
    exact hadd _ _ (hs n (by omega)) (ih fun i hi => hs i (by omega))

-- An active joint contributes at most its incoming and outgoing links.
-- If b active joints also have an active successor, this saves b links.
theorem countStep (a b : Nat) (hb : b ≤ a) :
    a ≤ 2*a-b ∧ 2*a-b ≤ 2*a := by omega

theorem activeBound (a : Nat → Nat) (h : a 0 = 1)
    (grow : ∀ j, a (j+1) ≤ 2*a j) (j : Nat) : a j ≤ 2^j := by
  induction j with
  | zero => rw [h]; decide
  | succ j ih =>
    have hu := grow j
    rw [Nat.pow_succ]
    omega

theorem fullBound (a : Nat → Nat) (h : a 0 = 1)
    (grow : ∀ j, a (j+1) ≤ 2*a j) (j k : Nat)
    (full : k ≤ a j) : k ≤ 5 ∨ (6 ≤ k ∧ k ≤ 2^j ∧ 3 ≤ j) := by
  have hu := activeBound a h grow j
  by_cases hp : j < 3
  · have hz : j = 0 ∨ j = 1 ∨ j = 2 := by omega
    rcases hz with hj|hj|hj <;> subst j <;> simp at hu <;> omega
  · omega

#print axioms openLoop
#print axioms extendRight
#print axioms extendLeft
#print axioms step
#print axioms coneStep
#print axioms telescope
#print axioms countStep
#print axioms activeBound
#print axioms fullBound
end OpenChains
