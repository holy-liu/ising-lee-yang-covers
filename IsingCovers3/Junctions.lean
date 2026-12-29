import Init

/-! Algebra for Junctions.md. The ordered argument uses the monotonicity
    of an unwrapped phase along a nonvanishing affine segment as input. -/
namespace Junctions
open Lean.Grind
variable {R : Type} [CommRing R]

def link (b p : R) := (1+b)+(1-b)*p

theorem same (b : R) : link b 1 = 2 := by unfold link; grind
theorem different (b : R) : link b (-1) = 2*b := by unfold link; grind

-- For p,q the two products of lifted spins, the signs of endpoints
-- select the appropriate inserted marks independently in the two copies.
theorem two_links (b c p q : R) :
    link b p * link c q =
    (1+b)*(1+c)+(1-b)*(1+c)*p+(1+b)*(1-c)*q+(1-b)*(1-c)*p*q := by
  unfold link; grind

theorem signs (x y : R) : link (-1) (x*y) = 2*x*y := by unfold link; grind

-- Cross product controlling the variation of argument of a line segment.
theorem orientation (a b c d s t : R) :
    (a+s*c)*(b+t*d)-(b+s*d)*(a+t*c)=(t-s)*(a*d-b*c) := by grind

section Corners
variable {L : Type} [LE L] {A : Type}
variable (left right : A)
def corners : Nat → List (List A)
  | 0 => [[]]
  | k+1 => (corners k).map (left :: ·) ++ (corners k).map (right :: ·)

-- The type A is the allowable interval.
-- near is a lower endpoint bound along every coordinate segment.
theorem select_corner (refl : ∀ a : L, a ≤ a)
    (trans : ∀ {a b c : L}, a ≤ b → b ≤ c → a ≤ c) (F : List A → L) (xs : List A)
    (near : ∀ (pre : List A) (x : A) (post : List A),
      F (pre ++ left :: post) ≤ F (pre ++ x :: post) ∨
      F (pre ++ right :: post) ≤ F (pre ++ x :: post)) :
    ∃ zs ∈ corners left right xs.length, F zs ≤ F xs := by
  induction xs generalizing F with
  | nil => exact ⟨[], by simp [corners], refl _⟩
  | cons x xs ih =>
    obtain ⟨zs, hz, h⟩ := ih (fun t => F (x :: t)) (fun a z b => near (x :: a) z b)
    rcases near [] x zs with hl | hr
    · exact ⟨left :: zs, by simp [corners, hz], trans hl h⟩
    · exact ⟨right :: zs, by simp [corners, hz], trans hr h⟩
end Corners
#print axioms same
#print axioms different
#print axioms two_links
#print axioms signs
#print axioms orientation
#print axioms select_corner
end Junctions
