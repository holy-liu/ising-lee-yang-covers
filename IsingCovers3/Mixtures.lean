import Init
/- A finite mixture of centred symmetric laws.
   The moments, weights and target comparison may live in any commutative ring. -/
namespace Mixtures
open Lean.Grind

structure Atom (R : Type) where
  w : R
  v : R
  m : R

variable {R : Type} [CommRing R]

def k (a : Atom R) : R := 3*a.v*a.v - a.m

def avg (f : Atom R → R) : List (Atom R) → R
  | [] => 0
  | a::l => a.w * f a + avg f l

def mass (l : List (Atom R)) := avg (fun _ => (1:R)) l

def term (h u : R) (a : Atom R) :=
  h - k a + 3*((a.v-u)*(a.v-u))

theorem cleared (h u : R) (l : List (Atom R)) :
    avg (term h u) l =
    mass l * (h+3*u*u) + avg Atom.m l - 6*u*avg Atom.v l := by
  unfold mass
  induction l with
  | nil => simp [avg]; grind
  | cons a l ih =>
    simp only [avg, ih]
    unfold term k
    grind

theorem mixture (h : R) (l : List (Atom R)) (hp : mass l = 1) :
    h - (3 * avg Atom.v l * avg Atom.v l - avg Atom.m l) =
    avg (term h (avg Atom.v l)) l := by
  rw [cleared, hp]
  grind

theorem sign (nn : R → Prop) (zero : nn 0)
    (add : ∀ a b, nn a → nn b → nn (a+b))
    (mul : ∀ a b, nn a → nn b → nn (a*b))
    (sq : ∀ a : R, nn (a*a)) (three : nn 3)
    (h : R) (l : List (Atom R)) (hp : mass l = 1)
    (hw : ∀ a ∈ l, nn a.w) (hk : ∀ a ∈ l, nn (h-k a)) :
    nn (h - (3 * avg Atom.v l * avg Atom.v l - avg Atom.m l)) := by
  rw [mixture h l hp]
  have hb (u : R) (s : List (Atom R)) (we : ∀ a ∈ s, nn a.w)
      (pos : ∀ a ∈ s, nn (h-k a)) : nn (avg (term h u) s) := by
    induction s with
    | nil => exact zero
    | cons a s ih =>
      rw [avg]
      have hm : a ∈ a::s := by simp
      apply add
      · exact mul _ _ (we a hm) (add _ _ (pos a hm) (mul _ _ three (sq (a.v-u))))
      · exact ih (fun b hb => we b (by simp [hb])) (fun b hb => pos b (by simp [hb]))
  exact hb _ _ hw hk

-- A fourth cumulant of a sum of two independent centred variables.
theorem independent (x y u v : R) :
    3*(x+y)*(x+y)-(u+v+6*x*y) = (3*x*x-u)+(3*y*y-v) := by grind

-- Hessian of a logarithmic sum of exponentials. The derivatives
-- here are represented by formal first and second jets.
theorem hessian (r s t a b c : R)
    (hr : s=r*a) (ht : t=r*(b+c)) :
    t*r-s*s=r*r*(b+(c-a*a)) := by rw [hr,ht]; grind

theorem telescope (a b c m n : R) :
    c-(n*m)*a=(c-n*b)+n*(b-m*a) := by grind

#print axioms cleared
#print axioms mixture
#print axioms sign
#print axioms independent
#print axioms hessian
#print axioms telescope
end Mixtures
