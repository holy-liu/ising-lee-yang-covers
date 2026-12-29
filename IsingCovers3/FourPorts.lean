import Init

/- Cyclic four-port comparison. A false index has sign +1. -/
namespace FourPorts
open Lean.Grind
variable {R : Type} [CommRing R]
abbrev Mat (R : Type) := Bool → Bool → R
def s (i : Bool) : R := if i then -1 else 1
def row (T : Mat R) (i : Bool) := T i false + T i true
def col (T : Mat R) (i : Bool) := T false i + T true i
def total (T : Mat R) := row T false + row T true
def a (T : Mat R) := T false false * T true true
def b (T : Mat R) := T false true * T true false
def d (T : Mat R) := a T - b T
def h (T : Mat R) := a T + b T

-- Concatenation at one selected position. If the parity is odd,
-- subtract the negative-spin contribution.
def joinAt (T U V : Mat R) (odd : Bool) (i j : Bool) : R :=
  U i false * T true true * V false j +
  (if odd then -1 else 1) * U i true * T false false * V true j

variable (T : Mat R)
def odd := joinAt T T T true
def ev := joinAt T T T false
theorem one (i j : Bool) :
    2*odd T i j = d T*(s i+s j)*T i j := by
  cases i <;> cases j <;> simp [odd,joinAt,d,a,b,s] <;> grind

theorem release (i j : Bool) :
    total T*T i j = row T i * col T j + d T * s i * s j := by
  cases i <;> cases j <;> simp [total,row,col,d,a,b,s] <;> grind

theorem releasedMark (i j : Bool) :
    total T*T i j * s i = row T i * col T j * s i + d T * s j ∧
    total T*T i j * s j = row T i * col T j * s j + d T * s i := by
  rw [release]
  cases i <;> cases j <;> simp [s] <;> grind

theorem pairLeft (i j : Bool) :
    joinAt T (odd T) T false i j = d T * a T * s i * T i j := by
  cases i <;> cases j <;> simp [odd,joinAt,d,a,b,s] <;> grind

theorem pairRight (i j : Bool) :
    joinAt T T (odd T) false i j = d T * a T * s j * T i j := by
  cases i <;> cases j <;> simp [odd,joinAt,d,a,b,s] <;> grind

theorem separate (i j : Bool) :
    2*odd T i j * ev T j i =
    d T * h T * (s i+s j) * T i i * T j j := by
  cases i <;> cases j <;> simp [odd,ev,joinAt,h,d,a,b,s] <;> grind

theorem tripleFirst (i : Bool) :
    joinAt T (odd T) (ev T) false i i = d T*a T*h T*s i*T i i := by
  cases i <;> simp [odd,ev,joinAt,h,d,a,b,s] <;> grind

theorem tripleLast (i : Bool) :
    joinAt T (ev T) (odd T) false i i = d T*a T*h T*s i*T i i := by
  cases i <;> simp [odd,ev,joinAt,h,d,a,b,s] <;> grind

theorem tripleMiddle (i : Bool) :
    joinAt T (ev T) (ev T) true i i = d T*d T*a T*s i*T i i := by
  cases i <;> simp [ev,joinAt,d,a,b,s] <;> grind

theorem tripleAll (i : Bool) :
    joinAt T (odd T) (odd T) true i i = d T*d T*a T*s i*T i i := by
  cases i <;> simp [odd,joinAt,d,a,b,s] <;> grind

theorem ad : 2*a T=h T+d T := by unfold h d; grind

#print axioms one
#print axioms release
#print axioms releasedMark
#print axioms pairLeft
#print axioms pairRight
#print axioms separate
#print axioms tripleFirst
#print axioms tripleLast
#print axioms tripleMiddle
#print axioms tripleAll
#print axioms ad
end FourPorts
