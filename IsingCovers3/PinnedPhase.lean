import Init

/-! Algebraic steps for PinnedPhase.md.
    The auxiliary series are derivatives in an arbitrary field coordinate.
    No trigonometric or graph-theoretic assumption enters the trace identities. -/
namespace PinnedPhase
open Lean.Grind
variable {R : Type} [CommRing R]

def power (x d : R) : Nat → R
  | 0 => 2
  | 1 => x
  | m+2 => x*power x d (m+1) - d*power x d m

def slope (x d a b : R) : Nat → R
  | 0 => 0
  | 1 => a
  | m+2 => a*power x d (m+1) + x*slope x d a b (m+1) -
           b*power x d m - d*slope x d a b m

theorem at_zero (d : R) (k : Nat) :
    power 0 d (2*k)=2*(-d)^k ∧ power 0 d (2*k+1)=0 := by
  induction k with
  | zero =>
    rw [show 2*0=0 by omega,power,power]
    grind
  | succ k ih =>
    rw [show 2*(k+1)=2*k+2 by omega]
    have a : power 0 d (2*k+2)=2*(-d)^(k+1) := by
      rw [power,ih.1,ih.2]
      grind
    refine ⟨a,?_⟩
    rw [show 2*k+2+1=2*k+1+2 by omega,power,a,ih.2]
    grind

def copies (r : R) : Nat → R
  | 0 => 0
  | k+1 => copies r k+r

-- Cleared identity for the derivative at even repetition lengths.
theorem even (d a b : R) (k : Nat) :
    d*slope 0 d a b (2*k) = (copies (1:R) k)*b*power 0 d (2*k) := by
  induction k with
  | zero => rw [show 2*0=0 by omega,slope,copies]; grind
  | succ k ih =>
    rw [show 2*(k+1)=2*k+2 by omega,slope,power,(at_zero d k).2]
    have z : copies (1:R) (k+1) = copies (1:R) k + 1 := by rw [copies]
    rw [z]
    calc
      _ = -d*b*power 0 d (2*k)-d*(d*slope 0 d a b (2*k)) := by grind
      _ = _ := by rw [ih]; grind

-- The odd derivative shows that the inherited zero is simple when a is nonzero.
theorem odd (d a b : R) (k : Nat) :
    slope 0 d a b (2*k+1) = (2*(copies (1:R) k)+1)*a*(-d)^k := by
  induction k with
  | zero => rw [show 2*0=0 by omega,slope,copies]; grind
  | succ k ih =>
    rw [show 2*(k+1)+1=2*k+1+2 by omega,slope,
        show 2*k+1+1=2*(k+1) by omega,
        (at_zero d (k+1)).1,(at_zero d k).2,ih]
    have z : copies (1:R) (k+1) = copies (1:R) k + 1 := by rw [copies]
    rw [z]
    grind

-- Imaginary part after rotation by the conjugate square of the base.
theorem turn (a b c d : R) :
    (a*a-b*b)*(2*c*d)-2*a*b*(c*c-d*d) =
    2*(a*c+b*d)*(a*d-b*c) := by grind

#print axioms at_zero
#print axioms even
#print axioms odd
#print axioms turn
end PinnedPhase
