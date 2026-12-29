import Init

/-! Theta.md. Sign-free identities in a commutative ring, followed by a
    cone implication. The graph/transfer inputs are in the note. -/
namespace Theta
open Lean.Grind
variable {R : Type} [CommRing R]

-- Moving the third mark over a bridge. x is its spin and y the next spin.
theorem move (x y t u v : R) (hx : x*x=1) (hy : y*y=1) :
    ((u+v+x-x*u*v) - t*(u+v+y-y*u*v) - (1-t)*(u+v)) * (1+t*x*y)
      = (1-t^2)*x*(1-u*v) := by
  have a : (x-t*y)*(1+t*x*y)=(1-t^2)*x := by
    calc
      _ = x + t*y*(x*x-1) - t^2*x*(y*y) := by grind
      _ = _ := by rw [hx,hy]; grind
  calc
    _ = ((x-t*y)*(1+t*x*y))*(1-u*v) := by grind
    _ = _ := by rw [a]

-- Each row gives a conditional mean. A and B are the row sums.
theorem slope (a b c d : R) :
    (a-b)*(c+d)-(c-d)*(a+b) = 2*(a*d-b*c) := by grind

theorem opposite (a b c d : R) :
    ((a+b)*(c+d)-(a*d-b*c))^2-(a*c-b*d)^2 = 4*b*c*((a+b)*(c+d)) := by
  grind

def N (a b c d e f : R) := c+d*a+f+e*b
def score (a b c d e f C z : R) := z*(c*f + d*a*f+ e*b*c) + d*e*C
def maj (a b c d C : R) := a+b+(c+d*a)-d*b-c*C
def gap (a b c d e f C V L z : R) :=
    N (L*a) (L*b) c d e f * (1 + score a b c d e f C z) -
    N a b c d e f * (1 + score (L*a) (L*b) c d e f V z)

theorem factor (a b c d e f C V L z : R) :
    gap a b c d e f C V L z =
    (L-1)*d*((1-e)^2-z*f^2)*a +
    (L-1)*e*((1-d)^2-z*c^2)*b +
    (L-1)*d*e*(maj a b c d C + maj b a f e C) +
    (L*C - V - (L-1))*d*e*N a b c d e f := by
  unfold gap N score maj
  grind

theorem positive (pos : R → Prop)
    (add : ∀ a b, pos a → pos b → pos (a+b))
    (mul : ∀ a b, pos a → pos b → pos (a*b))
    {a b c d e f C V L z : R}
    (ha : pos a) (hb : pos b) (hn : pos (N a b c d e f))
    (hp : pos (maj a b c d C)) (hq : pos (maj b a f e C))
    (ht : pos ((L-1)*d*((1-e)^2-z*f^2)))
    (hu : pos ((L-1)*e*((1-d)^2-z*c^2)))
    (hy : pos ((L-1)*d*e)) (hv : pos ((L*C - V - (L-1))*d*e)) :
    pos (gap a b c d e f C V L z) := by
  rw [factor]
  exact add _ _ (add _ _ (add _ _ (mul _ _ ht ha) (mul _ _ hu hb))
           (mul _ _ hy (add _ _ hp hq))) (mul _ _ hv hn)

theorem coincident (a c d e f V inc z : R) :
    N (a+inc) (a+inc) c d e f * (1 + score a a c d e f 1 z) -
    N a a c d e f * (1 + score (a+inc) (a+inc) c d e f V z) =
    inc*d*((1-e)^2-z*f^2) + inc*e*((1-d)^2-z*c^2) +
    4*inc*d*e + (1-V)*d*e*N a a c d e f := by
  unfold N score
  grind

#print axioms coincident
#print axioms move
#print axioms slope
#print axioms opposite
#print axioms factor
#print axioms positive
end Theta
