import Init

/-! BundleTrees.md. Algebra over a commutative ring, with all
    comparisons expressed using a cone. -/
namespace BundleTrees
open Lean.Grind
variable {R : Type} [CommRing R]

-- Add one incident edge. x and y are the old and new reduced totals.
theorem step (p b c x y t g : R) (hy : y*(1+t*x)=x+t) :
    p+t*b-y*g*(1+t*c)=(p-x*g)+t*(b-g)+t*(x-c)*y*g := by
  calc
    _ = (p-x*g)+t*(b-g)+t*(x-c)*y*g+((x+t)-y*(1+t*x))*g := by grind
    _ = _ := by rw [hy]; grind

theorem denominator (c x t : R) :
    1+t*c=(1+t*x)-t*(x-c) := by grind

-- When restoring at a second, distinct target v the old correlation is
-- the first reduced coupling times the original two-point function.
theorem two (x d : R) : x-x*d=x*(1-d) := by grind

theorem attach (p q c a b z : R) :
    (p+c*b)*(1+z*q*a)-(p+c*a)*(1+z*q*b)=(b-a)*(c-z*p*q) := by grind

theorem uniform (nn : R → Prop)
    (add : ∀ a b, nn a → nn b → nn (a+b))
    (mul : ∀ a b, nn a → nn b → nn (a*b))
    {g p b c x y t inv : R} (hy : y*(1+t*x)=x+t)
    (hi : inv*(1+t*c)=1)
    (hinv : nn inv) (ht : nn t) (hg : nn g) (hn : nn y)
    (hp : nn (p-x*g)) (hb : nn (b-g)) (hc : nn (x-c)) :
    nn ((p+t*b)*inv-y*g) := by
  have h : (p+t*b)*inv-y*g=(p+t*b-y*g*(1+t*c))*inv := by
    calc
      _ = (p+t*b-y*g*(1+t*c))*inv+y*g*(inv*(1+t*c)-1) := by grind
      _ = _ := by rw [hi]; grind
  rw [h,step _ _ _ _ _ _ _ hy]
  exact mul _ _ (add _ _ (add _ _ hp (mul _ _ ht hb))
    (mul _ _ (mul _ _ (mul _ _ ht hc) hn) hg)) hinv

-- Cardinalities of a prefix path and of the first conflicting pair.
theorem lengths (d r : Nat) :
    (d+1)+1=d+2 ∧ (d+1)+r=d+r+1 := by omega

#print axioms step
#print axioms denominator
#print axioms two
#print axioms attach
#print axioms uniform
#print axioms lengths
end BundleTrees
