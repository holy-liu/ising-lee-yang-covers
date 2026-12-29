import Init

/-! ThreeSheets.md. Pinned numerator, the resulting variance, and
    the degree induction. All Ising expansions are given in the note. -/
namespace ThreeSheets
open Lean.Grind
variable {R : Type} [CommRing R]

theorem select (a b c t : R) :
    a+b+c+a*b*c-t*(1+a*b+a*c+b*c) =
    (a-t)*(1+b*c)+(b-t)*(1+a*c)+(c-t)*(1+a*b)-2*a*b*c+2*t := by grind

theorem allEqual (a b c t : R) :
    2*(a+b+c+a*b*c-t*(1+a*b+a*c+b*c)) =
      (1-t)*(1+a)*(1+b)*(1+c)-(1+t)*(1-a)*(1-b)*(1-c) := by
  grind

-- u and v are the two X pins, p and q are the two G pins.
theorem pinned (u v p q : R) :
    4*((u+v)*(u*p^2-v*q^2)-(u-v)*(u*p^2+v*q^2)) =
      2*((u+v)^2-(u-v)^2)*(p+q)*(p-q) := by grind

theorem variance (u v : R) :
    (u+v)^2-(u-v)^2=4*u*v := by grind

-- In the fourth-sheet limiting example the leading constant 12 is removed.
theorem rational (a w : R) (ha : (3-w)*a=3) :
    3*a+(1-w)*a^3-1-3*(1-w)*a^2 =
        -2*a^3+9*a^2-6*a-1 := by
  calc
    _ = -2*a^3+9*a^2-6*a-1 +
        (a^2-3*a)*((3-w)*a-3) := by grind
    _ = _ := by rw [ha]; grind

-- The coefficient of order 12 after scaling by 3^12.
theorem negative :
    (-2 : Int)*1820+9*455-6*91-13 = -104 := by decide

-- R records the coefficient sign of a partition ratio. A records the
-- coefficient signs for all marks needed in its logarithmic derivative.
theorem bootstrap (R A : Nat → Prop) (initial : R 0)
    (gap : ∀ n, (∀ i, i < n → R i) → A n)
    (ratio : ∀ n, (∀ i, i ≤ n → R i) → (∀ i, i ≤ n+1 → A i) → R (n+1)) :
    (∀ n, R n) ∧ (∀ n, A n) := by
  have h : ∀ n, ∀ j, j ≤ n → R j := by
    intro n
    induction n with
    | zero =>
      intro j hj
      have : j=0 := by omega
      exact this.symm ▸ initial
    | succ n ih =>
      intro j hj
      by_cases small : j ≤ n
      · exact ih j small
      · have : j=n+1 := by omega
        rw [this]
        apply ratio n ih
        intro i hi
        exact gap i (fun k hk => ih k (by omega))
  exact ⟨fun n => h n n (by omega), fun n => gap n (fun i _ => h i i (by omega))⟩

#print axioms select
#print axioms allEqual
#print axioms pinned
#print axioms variance
#print axioms rational
#print axioms negative
#print axioms bootstrap
end ThreeSheets
