import Init

/-! Algebra and the odd projection in StarGroups.md. No analytic identities
    about partition functions are assumed in the polynomial checks. -/
namespace StarGroups
open Lean.Grind
variable {R : Type} [CommRing R]

-- u,v are the plus weights for A and B. x,y are the minus weights.
-- t,s are the plus and minus weights for the original root.
theorem numerator (u v x y t s : R) :
    (u*v-x*y)*(t+s)-(t-s)*(u*v+x*y)=2*(u*v*s-x*y*t) := by grind

-- a and a' stand for exp(+/- A) and b and b' for exp(+/- B).
theorem separate (a a' b b' : R) :
    2*(a*b-a'*b')=(a-a')*(b+b')+(b-b')*(a+a') := by grind

-- Retain the part odd in the signs of the recorded components.
theorem oddPart (f b b' d d' : R) :
    f*(b*d+b'*d')+(-f)*(b*d'+b'*d)=f*(b-b')*(d-d') := by grind

-- Unnormalized difference of magnetizations on the second star.
theorem outerSum (u x v y : R) :
    2*(u*y-x*v)=(u-x)*(v+y)-(v-y)*(u+x) := by grind

-- Splitting the root and adding back its field.
theorem gluing (u x v y : R) :
    2*(u*v+x*y)=(u+x)*(v+y)+(u-x)*(v-y) := by grind

theorem attach (p q a b z : R) :
    (p+q)*(1+z*a*b)-(a+b)*(1+z*p*q)=
    (p-a)*(1-z*q*b)+(q-b)*(1-z*p*a) := by grind

theorem field (p a f z : R) :
    (p+f)*(1+z*a*f)-(a+f)*(1+z*p*f)=(p-a)*(1-z*f*f) := by grind

-- A shared auxiliary branch at a different attachment site.
theorem common (p a f z r : R) :
    (p+r*f)*(1+r*z*a*f)-(a+r*f)*(1+r*z*p*f)=(p-a)*(1-r*r*z*f*f) := by grind

-- Nonnegativity and products of the scalar factors.
theorem gapSum (nn : R → Prop)
    (zero : nn 0) (add : ∀ a b, nn a → nn b → nn (a+b))
    (mul : ∀ a b, nn a → nn b → nn (a*b))
    (l : List (R × R × R × R × R))
    (terms : ∀ a ∈ l, nn a.1 ∧ nn a.2.1 ∧ nn a.2.2.1 ∧
      nn a.2.2.2.1 ∧ nn a.2.2.2.2) :
    nn (l.foldr (fun a s =>
      a.1*a.2.1*a.2.2.1*a.2.2.2.1*a.2.2.2.2+s) 0) := by
  induction l with
  | nil => exact zero
  | cons x xs ih =>
    obtain ⟨h1,h2,h3,h4,h5⟩ := terms x (by simp)
    exact add _ _ (mul _ _ (mul _ _ (mul _ _ (mul _ _ h1 h2) h3) h4) h5)
      (ih (fun y hy => terms y (List.mem_cons_of_mem _ hy)))

#print axioms numerator
#print axioms separate
#print axioms oddPart
#print axioms outerSum
#print axioms gluing
#print axioms attach
#print axioms field
#print axioms common
#print axioms gapSum
end StarGroups
