import FourPorts
/- Two contact sites on a ring. Only elementary matrix calculations,
   the order induction and the five-link scalar identity are formalized. -/
namespace RingSplitting
open Lean.Grind FourPorts
variable {R : Type} [CommRing R]

def mm (P Q : Mat R) (i j : Bool) := P i false * Q false j + P i true * Q true j
def tr (P : Mat R) := P false false + P true true
def imbalance (P : Mat R) := P false false - P true true
def id2 : Mat R := fun i j => if i == j then 1 else 0
def power (P : Mat R) : Nat → Mat R
  | 0 => id2
  | n+1 => mm (power P n) P

theorem assoc (A B C : Mat R) :
    mm (mm A B) C = mm A (mm B C) := by
  funext i j
  simp [mm]
  grind

theorem powers (T : Mat R) (m n : Nat) :
    power T (m+n) = mm (power T m) (power T n) := by
  induction n with
  | zero =>
    funext i j
    cases j <;> simp [power, mm, id2] <;> grind
  | succ n ih =>
    rw [Nat.add_succ, power, power, ih, assoc]

theorem detProduct (A B : Mat R) : d (mm A B) = d A*d B := by
  simp [d,a,b,mm]
  grind

theorem detPower (T : Mat R) (n : Nat) :
    d (power T n) = (d T)^n := by
  induction n with
  | zero => simp [power,d,a,b,id2]; grind
  | succ n ih => rw [power,detProduct,ih]; grind

theorem splitTwo (P R' : Mat R) (i j : Bool) :
    P i i * mm R' P j j - P i j * mm R' P j i =
      if i == j then 0 else d P * R' j j := by
  cases i <;> cases j <;> simp [mm,d,a,b] <;> grind

theorem lengths (T : Mat R) (p k : Nat) (i j : Bool) :
    power T p i i * power T (k+p) j j -
      power T p i j * power T (k+p) j i =
      if i == j then 0 else (d T)^p * power T k j j := by
  rw [powers,splitTwo,detPower]

theorem small (P R' : Mat R) (i : Bool) :
    P i i * tr (mm R' P) - mm P (mm R' P) i i =
      d P * R' (!i) (!i) := by
  cases i <;> simp [tr,mm,d,a,b] <;> grind

theorem large (Q R' : Mat R) (i : Bool) :
    mm R' Q i i * tr Q - mm (mm R' Q) Q i i =
      d Q * R' i i := by
  cases i <;> simp [tr,mm,d,a,b] <;> grind

theorem traceSplit (P R' : Mat R) :
    tr P * tr (mm R' P) - tr (mm P (mm R' P)) =
      d P * tr R' := by
  simp [tr,mm,d,a,b]
  grind

theorem nextMatrix (P T : Mat R) (i j : Bool) :
    mm (mm P T) T i j = tr T * mm P T i j - d T * P i j := by
  cases j <;> simp [mm,tr,d,a,b] <;> grind

theorem successor (l d u v x y : R) :
    (l*v-d*u)*y - v*(l*y-d*x) = d*(v*x-u*y) := by grind

-- The induction uses a fixed total n. The index p is the length
-- on the marked side and n-p is the length split off it.
theorem ratioInduction (nn : R → Prop) (hadd : ∀ a b, nn a → nn b → nn (a+b))
    (hmul : ∀ a b, nn a → nn b → nn (a*b)) (one : nn 1)
    (n : Nat) (r u : Nat → R)
    (hs : ∀ p, 0 < p → p < n → 2*p ≤ n → nn (r p))
    (hl : ∀ p, 0 < p → p < n → n < 2*p →
      nn (u p) ∧ r p = 1 + u p * r (2*p-n)) :
    ∀ p, 0 < p → p < n → nn (r p) := by
  intro p
  induction p using Nat.strongRecOn with
  | ind p ih =>
    intro hp hpn
    by_cases h : 2*p ≤ n
    · exact hs p hp hpn h
    obtain ⟨hu,he⟩ := hl p hp hpn (by omega)
    rw [he]
    exact hadd _ _ one (hmul _ _ hu (ih (2*p-n) (by omega) (by omega) (by omega)))

theorem markedGap (y x e r h c t : R)
    (hpart : 1 = r + h*c) (hspin : x = r*y + h*(e*c-t)) :
    y-x = h*(t+c*(y-e)) := by
  calc
    _ = (r+h*c)*y-x := by rw [← hpart]; grind
    _ = _ := by rw [hspin]; grind

theorem threeRing (T : Mat R) :
    2 * tr T * tr T * (a T + 3*b T) * tr (mm T T) =
      2 * tr T * tr (mm T T) * tr (mm (mm T T) T) -
      imbalance (mm T T) * (imbalance T * tr (mm (mm T T) T)
        + imbalance (mm (mm T T) T)*tr T) := by
  simp [tr,mm,imbalance,a,b]
  grind

theorem removeMark (A D p q r s : R) :
    A*(p*A+q*D) - D*(r*A+s*D) +
      A*(p*A+q*D) - D*(r*A+s*D) =
      (A+D)*((p*A+q*D)-(r*A+s*D)) +
      (A-D)*((p*A+q*D)+(r*A+s*D)) := by grind

#print axioms assoc
#print axioms powers
#print axioms detProduct
#print axioms detPower
#print axioms splitTwo
#print axioms lengths
#print axioms small
#print axioms large
#print axioms traceSplit
#print axioms nextMatrix
#print axioms successor
#print axioms ratioInduction
#print axioms markedGap
#print axioms threeRing
#print axioms removeMark
end RingSplitting
