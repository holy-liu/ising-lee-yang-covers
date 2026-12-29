import Init

/-! Algebra of the angular split and of a marked degree-two vertex.
    The positive maximum argument uses the scalar identity deficit. -/
namespace TwistDescent
open Lean.Grind
variable {R : Type} [CommRing R]

-- The cosine factors have been divided out. a and b are first angular
-- derivatives and c is the mixed derivative of the weakened partition.
def tilt (f a b c u v : R) := f+u*a-v*b-u*v*c

theorem simultaneous {f a b c u v d : R}
    (hd : u*v=d) (ha : u*a=v*b) (hz : f-d*c=0) :
    tilt f a b c u v=0 ∧ tilt f a b c (-u) (-v)=0 := by
  unfold tilt
  grind

theorem average (f a b c u v : R) :
    tilt f a b c u v + tilt f a b c (-u) (-v)=2*(f-u*v*c) := by
  unfold tilt
  grind

def w (p q u v : R) := (1-p*u)*(1+q*v)

theorem deficit (p q u v x : R) :
    2*(1+x*(u*v))-w p q u v-w p q (-u) (-v) =
    2*(x+p*q)*(u*v) := by
  unfold w
  grind

-- If both neighbors were bounded above by the central value, the
-- right side would be strictly positive for a positive maximum.
theorem telescope (p q u v x L A B : R)
    (h : w p q u v*A+w p q (-u) (-v)*B=2*(1+x*(u*v))*L) :
    0=w p q u v*(L-A)+w p q (-u) (-v)*(L-B)+
          (2*(x+p*q)*(u*v))*L := by
  rw [← deficit]
  grind

theorem series_left (a b : R) :
    (a+b)*(1-a*b)-(b-a)*(1+a*b)=2*a*(1-b*b) := by grind

theorem series_right (a b : R) :
    (a+b)*(1-a*b)+(b-a)*(1+a*b)=2*b*(1-a*a) := by grind

-- a is the number of active vertices, b the inactive count,
-- e the number of edges and r the cycle rank.
theorem low_rank (a b e r : Nat) (h : e+1=r+a+b)
    (ha : 4 ≤ a) (hs : 2*a ≤ e) (hi : 2*a+3*b ≤ 2*e) :
    3 ≤ r := by omega

theorem size (a b : Nat) (ha : 4 ≤ a) (hb : 2 ≤ b) : 6 ≤ a+b := by omega

#print axioms simultaneous
#print axioms average
#print axioms deficit
#print axioms telescope
#print axioms series_left
#print axioms series_right
#print axioms low_rank
#print axioms size
end TwistDescent
