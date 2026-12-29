import Init

/-! Cyclic reconnection, CycleRatio.md §2.
A flag is one of the two possible signs. No positivity assumption is used here. -/
namespace CycleTransfer
open Lean.Grind
variable {R : Type} [CommRing R]
variable (T : Bool → Bool → R)

def row (i : Bool) := T i false + T i true
def col (i : Bool) := T false i + T true i
def total := row T false + row T true
def det := T false false * T true true - T false true * T true false
def mismatch (i j : Bool) : R := if i = j then 0 else 1

-- The three elementary graph operations in (5).
theorem opening (i : Bool) :
    total T * T i i - col T i * row T i = det T := by
  cases i <;> simp only [total, row, col, det] <;> grind

theorem appending (i j : Bool) :
    row T i * T j j - T i j * row T j = det T * mismatch i j := by
  cases i <;> cases j <;> simp [row, det, mismatch] <;> grind

theorem prepending (i j : Bool) :
    T i i * col T j - col T i * T i j = det T * mismatch i j := by
  cases i <;> cases j <;> simp [col, det, mismatch] <;> grind

-- The last identity of (4) combined with the change in the closing row.
theorem closing (i j k : Bool) :
    (col T i * row T j - total T * T j i) * T i k + det T * T j k =
    det T * mismatch i j * col T k := by
  cases i <;> cases j <;> cases k <;>
    simp [row, col, total, det, mismatch] <;> grind

def last : Bool → List Bool → Bool
  | i, [] => i
  | _, j::xs => last j xs

def loops : List Bool → R
  | [] => 1
  | j::xs => T j j * loops xs

def path : Bool → List Bool → R
  | _, [] => 1
  | i, j::xs => T i j * path j xs

-- Losses for extending the chain, omitting the common incoming column.
def losses : Bool → List Bool → R
  | _, [] => 0
  | i, j::xs => mismatch i j * loops T xs + T i j * losses j xs

theorem telescope (i : Bool) (xs : List Bool) :
    row T i * loops T xs - path T i xs * row T (last i xs) =
    det T * losses T i xs := by
  induction xs generalizing i with
  | nil => simp [loops, path, losses, last]; grind
  | cons j xs ih =>
    simp only [loops, path, losses, last]
    have a := appending T i j
    have b := ih j
    calc
      _ = (row T i * T j j - T i j * row T j) * loops T xs +
             T i j * (row T j * loops T xs - path T j xs * row T (last j xs)) := by grind
      _ = _ := by rw [a, b]; grind

def gap (i : Bool) (xs : List Bool) :=
  T i i * loops T xs - path T i xs * T (last i xs) i

def block (i j : Bool) (xs : List Bool) :=
  col T i * losses T i (j::xs) + mismatch i (last j xs) * col T j * path T j xs

theorem gap_rec (i j : Bool) (xs : List Bool) :
    total T * gap T i (j::xs) = det T * (gap T j xs + block T i j xs) := by
  let k := last j xs
  have a := opening T i
  have b := telescope T i (j::xs)
  have c := closing T i k j
  have d : path T i (j::xs) = T i j * path T j xs := rfl
  have e : last i (j::xs) = k := rfl
  have f : last j xs = k := rfl
  unfold gap block
  rw [e, f]
  rw [e] at b
  calc
    _ = (total T * T i i - col T i * row T i) * loops T (j::xs) +
        col T i * (row T i * loops T (j::xs) - path T i (j::xs) * row T k) +
        (col T i * row T k - total T * T k i) * path T i (j::xs) := by grind
    _ = det T * (T j j * loops T xs - path T j xs * T k j) +
        det T * (col T i * losses T i (j::xs)) +
        ((col T i * row T k - total T * T k i) * T i j +
          det T * T k j) * path T j xs := by
           rw [a,b,d,loops]
           grind
    _ = _ := by rw [c]; grind

def expansion (r : R) : Bool → List Bool → R
  | _, [] => 0
  | i, j::xs => r * (expansion r j xs + block T i j xs)

theorem cyclic_transfer (u : R) (h : total T * u = 1) (i : Bool) (xs : List Bool) :
    gap T i xs = expansion T (det T * u) i xs := by
  induction xs generalizing i with
  | nil => simp [gap, expansion, loops, path, last]; grind
  | cons j xs ih =>
    calc
      _ = total T * gap T i (j::xs) * u := by
        rw [show total T * gap T i (j::xs) * u = gap T i (j::xs) * (total T * u) by grind, h]
        grind
      _ = _ := by rw [gap_rec, ih, expansion]; grind

#print axioms cyclic_transfer
#print axioms prepending
end CycleTransfer
