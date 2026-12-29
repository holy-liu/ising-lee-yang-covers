import Init
/- Finite parts of CriticalDouble.md.
   Component sizes and factorizations are hypotheses from the graph proof.
   All activation increments and their telescoping are over integers. -/
namespace CriticalDouble
open Lean.Grind

-- Activating a labelled connected component changes the partition by
-- a square-zero factor. This checks the reciprocal and the factorization.
theorem activation {R : Type} [CommRing R] (p q d a : R)
    (hq : p*q = 1) (hd : d*d = 0) :
    p-d*a = p*(1-d*a*q) ∧
    (p-d*a)*(q+d*a*q*q) = 1 ∧ (d*a*q)*(d*a*q) = 0 := by
  constructor
  · have h : p*d*a*q = d*a := by
      calc
        p*d*a*q = (p*q)*(d*a) := by grind
        _ = d*a := by rw [hq]; grind
    grind
  constructor
  · have hh : p*d*a*q*q = d*a*q := by
      calc
        p*d*a*q*q = (p*q)*(d*a*q) := by grind
        _ = d*a*q := by rw [hq]; grind
    have h0 : (d*a)*(d*a*q*q) = 0 := by
      calc
        (d*a)*(d*a*q*q) = d*d*(a*a*q*q) := by grind
        _ = 0 := by rw [hd]; grind
    grind
  · calc
      (d*a*q)*(d*a*q) = d*d*(a*q*a*q) := by grind
      _ = 0 := by rw [hd]; grind

-- A second negative even support lives on the root side or the other
-- side. In the first case its removal loses at least its size. In the
-- second, the first support is restored to the root side.
theorem orderTest (u v a b : Nat) (rootSide : Prop)
    (hu : 0 < u) (hv : 0 < v)
    (left : rootSide → b+v ≤ a) (right : ¬rootSide → a+u ≤ b) :
    (b < a ↔ rootSide) ∧ (a < b ↔ ¬rootSide) ∧ a ≠ b := by
  by_cases h : rootSide
  · have := left h
    simp [h]; omega
  · have := right h
    simp [h]; omega

-- Sum positive weights times two nonnegative deletion coefficients.
structure Step where
  w : Int
  a : Int
  b : Int

def delta (s : Step) : Int := s.w*s.a*s.b
def good (s : Step) : Prop := 0 < s.w ∧ 0 ≤ s.a ∧ 0 ≤ s.b
def strict (s : Step) : Prop := 0 < s.a ∧ 0 < s.b

def run : Int → List Step → Int
  | z, [] => z
  | z, s::l => run (z+delta s) l

theorem monotone (l : List Step) (z : Int) (h : ∀ s ∈ l, good s) :
    z ≤ run z l := by
  induction l generalizing z with
  | nil => exact Int.le_refl z
  | cons s l ih =>
    have hh := h s (by simp)
    have hd := Int.mul_nonneg (Int.mul_nonneg (Int.le_of_lt hh.1) hh.2.1) hh.2.2
    rw [run]
    exact Int.le_trans (Int.le_add_of_nonneg_right hd)
      (ih _ (fun r hr => h r (by simp [hr])))

theorem positive (l : List Step) (z : Int) (h : ∀ s ∈ l, good s)
    (s : Step) (hs : s ∈ l) (hp : strict s) : z < run z l := by
  induction l generalizing z with
  | nil => simp at hs
  | cons r l ih =>
    have hh := h r (by simp)
    have hl : ∀ q ∈ l, good q := fun q hq => h q (by simp [hq])
    rw [run]
    rcases List.mem_cons.mp hs with eq | hm
    · subst r
      have hd : 0 < delta s := Int.mul_pos (Int.mul_pos hh.1 hp.1) hp.2
      have := monotone l (z+delta s) hl
      omega
    · have hd : 0 ≤ delta r :=
        Int.mul_nonneg (Int.mul_nonneg (Int.le_of_lt hh.1) hh.2.1) hh.2.2
      have := ih (z+delta r) hl hm
      omega

-- In the strict two-component case keep the first negative prefix
-- on the root side when the whole middle support is positive.
theorem signs (whole front rest : Bool)
    (h : whole = (front ^^ rest)) (hw : whole = false)
    (hp : front = true) : rest = true := by
  rw [hw, hp] at h
  cases rest
  · exact Bool.noConfusion (show false = true from h)
  · rfl

#print axioms activation
#print axioms orderTest
#print axioms monotone
#print axioms positive
#print axioms signs
end CriticalDouble
