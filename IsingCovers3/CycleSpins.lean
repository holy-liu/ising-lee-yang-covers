import Init

/-! CycleSpins.md, the two path recurrences and the numerator in (4).
F n below means the polynomial F_(n-1) of the note, so F 0 = F_(-1). -/
namespace CycleSpins
open Lean.Grind
variable {R : Type} [CommRing R]

def F (d : R) : Nat → R
  | 0 => 0
  | 1 => 1
  | n+2 => F d (n+1) - d*F d n

theorem add_one (d : R) (k l : Nat) :
    F d (k+l+1) = F d (k+1) * F d (l+1) - d * F d k * F d l := by
  have both : ∀ n, (F d (k+n+1) = F d (k+1) * F d (n+1) - d * F d k * F d n) ∧
     (F d (k+n+2) = F d (k+1) * F d (n+2) - d * F d k * F d (n+1)) := by
    intro n
    induction n with
    | zero => simp only [Nat.add_zero,F]; constructor <;> grind
    | succ n ih =>
        constructor
        · exact ih.2
        · rw [show k+n.succ+2=k+n+1+2 by omega, F, ih.1, ih.2,
              show F d (n.succ+2)= F d (n+2)-d*F d (n+1) by rw [F],
              show F d (n+2) = F d (n+1)-d*F d n by rw [F]]
          grind
  exact (both l).1

theorem add_zero (d : R) (k l : Nat) :
    F d (k+l) = F d k * F d (l+1) + F d (k+1)*F d l - F d k*F d l := by
  cases k with
  | zero => simp only [Nat.zero_add,F]; grind
  | succ k =>
    rw [show k+1+l=k+l+1 by omega,add_one,F]; grind

theorem transfer_numerator (d C A B : R) (k l : Nat) :
    F d (k+l+1) * C -
      ((F d (k+1)*F d (l+1)+d*F d k*F d l)*C
       - A*F d k*F d (l+1) - B*F d (k+1)*F d l)
      - 2*d*F d (k+l)
    = (A-2*d)*F d k*F d (l+1) + (B-2*d)*F d (k+1)*F d l +
       2*d*(1-C)*F d k*F d l := by
  rw [add_one d k l,add_zero d k l]
  grind

theorem opposite (a b c d : R) :
    2*(a*d+b*c)-2*(a*d-b*c) = 4*b*c := by grind

theorem pole_restore (s L C X p q : R) :
    L*s*(1+p*q*C)-s*(1+p*q*X) =
    s*((L-1)+p*q*(L*C-X)) := by grind

#print axioms transfer_numerator
#print axioms opposite
#print axioms pole_restore
end CycleSpins
