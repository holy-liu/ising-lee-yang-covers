import Init

/-! Spectral comparison with a polynomial of positive weights.
    h represents rho*w, u represents 1/(1-h).  Each list item has the
    constant c, the slope d, and a paired denominator inverse y. -/
namespace Decorated
open Lean.Grind
variable {R : Type} [CommRing R]

structure Pair (R : Type) where
  c : R
  d : R
  y : R

def factor (h : R) (i : Pair R) := (i.c + i.d*(1-h))*i.y

def num (h : R) : List (Pair R) → R
  | [] => 1
  | i::xs => factor h i * num h xs

def base : List (Pair R) → R
  | [] => 1
  | i::xs => i.c * i.y * base xs

def weights (h : R) : List R → R
  | [] => 0
  | q::qs => q + h * weights h qs

variable (pos : R → Prop) (h u : R)
def allowed (i : Pair R) := pos i.c ∧ pos i.d ∧ pos i.y ∧ pos (factor h i)

theorem products
    (zero : pos 0) (one : pos 1)
    (add : ∀ a b, pos a → pos b → pos (a+b))
    (mul : ∀ a b, pos a → pos b → pos (a*b))
    (hu : u*(1-h)=1) (xs : List (Pair R))
    (good : ∀ i ∈ xs, allowed pos h i) :
    pos (num h xs) ∧ pos (base xs) ∧ pos (u*(num h xs-base xs)) := by
  induction xs with
  | nil =>
    simp only [num,base]
    rw [show u*(1-1)=0 by grind]
    exact ⟨one,one,zero⟩
  | cons i xs ih =>
    obtain ⟨hc,hd,hy,hf⟩ := good i (by simp)
    obtain ⟨hn,hb,he⟩ := ih (by intro j hj; exact good j (by simp [hj]))
    rw [num,base]
    refine ⟨mul _ _ hf hn, mul _ _ (mul _ _ hc hy) hb, ?_⟩
    have step (a b : R) :
        u*(factor h i*a-i.c*i.y*b)=
        i.d*i.y*a+i.c*i.y*(u*(a-b)) := by
      unfold factor
      calc
        _ = (u*(1-h))*(i.d*i.y*a)+i.c*i.y*(u*(a-b)) := by grind
        _ = _ := by rw [hu]; grind
    rw [step]
    exact add _ _ (mul _ _ (mul _ _ hd hy) hn) (mul _ _ (mul _ _ hc hy) he)

theorem polynomial
    (zero : pos 0) (ph : pos h)
    (add : ∀ a b, pos a → pos b → pos (a+b))
    (mul : ∀ a b, pos a → pos b → pos (a*b))
    (hu : u*(1-h)=1) (qs : List R) (good : ∀ q ∈ qs, pos q) :
    pos (weights 1 qs) ∧ pos (u*(weights 1 qs-weights h qs)) := by
  induction qs with
  | nil =>
    simp only [weights]
    rw [show u*(0-0)=0 by grind]
    exact ⟨zero,zero⟩
  | cons q qs ih =>
    obtain ⟨hc,he⟩ := ih (by intro j hj; exact good j (by simp [hj]))
    rw [weights,weights]
    have a : (1:R)*weights 1 qs=weights 1 qs := by grind
    rw [a]
    refine ⟨add _ _ (good q (by simp)) hc, ?_⟩
    have step (a b : R) :
        u*(q+a-(q+h*b))=a+h*(u*(a-b)) := by
      calc
        _ = (u*(1-h))*a+h*(u*(a-b)) := by grind
        _ = _ := by rw [hu]; grind
    rw [step]
    exact add _ _ hc (mul _ _ ph he)

theorem compare
    (zero : pos 0) (one : pos 1) (ph : pos h)
    (add : ∀ a b, pos a → pos b → pos (a+b))
    (mul : ∀ a b, pos a → pos b → pos (a*b))
    (hu : u*(1-h)=1) (xs : List (Pair R)) (qs : List R)
    (fg : ∀ i ∈ xs, allowed pos h i) (qg : ∀ q ∈ qs, pos q) :
    pos (u*(num h xs*weights 1 qs-base xs*weights h qs)) := by
  obtain ⟨_,hb,he⟩ := products pos h u zero one add mul hu xs fg
  obtain ⟨hc,hf⟩ := polynomial pos h u zero ph add mul hu qs qg
  have step (a b c d : R) : u*(a*c-b*d)=(u*(a-b))*c+b*(u*(c-d)) := by grind
  rw [step]
  exact add _ _ (mul _ _ he hc) (mul _ _ hb hf)

-- The first denominator inverse is u itself. The first numerator
-- factor is allowed to have negative nonconstant coefficients.
theorem leading
    (zero : pos 0) (one : pos 1) (ph : pos h)
    (add : ∀ a b, pos a → pos b → pos (a+b))
    (mul : ∀ a b, pos a → pos b → pos (a*b))
    (hu : u*(1-h)=1) (xs : List (Pair R)) (qs : List R)
    (fg : ∀ i ∈ xs, allowed pos h i) (qg : ∀ q ∈ qs, pos q)
    (c d : R) (hc : pos c) (hd : pos d) :
    pos (u*((c+d*(1-h))*num h xs*weights 1 qs-c*base xs*weights h qs)) := by
  have hn := (products pos h u zero one add mul hu xs fg).1
  have hw := (polynomial pos h u zero ph add mul hu qs qg).1
  have he := compare pos h u zero one ph add mul hu xs qs fg qg
  have step (a b s t : R) :
      u*((c+d*(1-h))*a*s-c*b*t)=d*a*s+c*(u*(a*s-b*t)) := by
    calc
      _ = (u*(1-h))*(d*a*s)+c*(u*(a*s-b*t)) := by grind
      _ = _ := by rw [hu]; grind
  rw [step]
  exact add _ _ (mul _ _ (mul _ _ hd hn) hw) (mul _ _ hc he)

#print axioms compare
#print axioms leading
end Decorated
