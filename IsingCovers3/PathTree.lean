import Mathlib.Analysis.SpecialFunctions.Trigonometric.Arctan
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

/-!
Scalar inequalities used in PathTree.md. The first argument works with
a real nonnegative field. The last bound permits both signs of the real
shift in the exact complex-field recursion.
-/
namespace FreePathTree
open Real Finset

theorem average_bound {I : Type} (s : Finset I) (w b : I → ℝ) (m : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hs : ∑ i ∈ s, w i = 1)
    (hb : ∀ i ∈ s, 0 ≤ b i ∧ b i ≤ m) :
    0 ≤ ∑ i ∈ s, w i * b i ∧ ∑ i ∈ s, w i * b i ≤ m := by
  constructor
  · exact sum_nonneg fun i hi => mul_nonneg (hw i hi) (hb i hi).1
  calc
    _ ≤ ∑ i ∈ s, w i * m :=
      sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (hb i hi).2 (hw i hi)
    _ = m := by rw [← sum_mul,hs,one_mul]

theorem increment {p u v m : ℝ} (hp : 0 ≤ p) (hu : 0 ≤ u) (hv : 0 ≤ v)
    (hm : v ≤ m) :
    arctan (p*v/(1+p*u)) ≤ arctan (p*m) := by
  rw [arctan_le_arctan_iff,div_le_iff₀ (by positivity)]
  calc
    p*v ≤ p*m := mul_le_mul_of_nonneg_left hm hp
    _ ≤ p*m*(1+p*u) := by
      have := hv.trans hm
      nlinarith [mul_nonneg (mul_nonneg hp this) (mul_nonneg hp hu)]

theorem increment_strict {p u v m : ℝ} (hp : 0 < p) (hu : 0 < u)
    (hm : 0 < m) (hv : v ≤ m) :
    arctan (p*v/(1+p*u)) < arctan (p*m) := by
  apply arctan_strictMono
  rw [div_lt_iff₀ (by positivity)]
  nlinarith [mul_le_mul_of_nonneg_left hv hp.le, mul_pos (mul_pos hp hm) (mul_pos hp hu)]

theorem sin_atan (u : ℝ) : Real.sin (arctan u) = u * Real.cos (arctan u) := by
  rw [sin_arctan,cos_arctan]
  ring

theorem atan_bound {u v t : ℝ} (ht : 0 ≤ t)
    (h : (u+v)*(1-t^2) - 2*t*(1-u*v) ≤ 0) :
    arctan u + arctan v ≤ 2*arctan t := by
  by_contra! hb
  have hm : arctan u + arctan v - 2*arctan t < π := by
    linarith [arctan_lt_pi_div_two u, arctan_lt_pi_div_two v, arctan_nonneg.mpr ht]
  have hp := sin_pos_of_pos_of_lt_pi (sub_pos.mpr hb) hm
  have he : Real.sin (arctan u + arctan v - 2 * arctan t) =
      ((u+v)*(1-t^2) - 2*t*(1-u*v)) *
      (Real.cos (arctan u) * Real.cos (arctan v) * Real.cos (arctan t)^2) := by
    rw [two_mul,Real.sin_sub,Real.sin_add,Real.cos_add,Real.cos_add,Real.sin_add]
    simp only [sin_atan]
    ring
  rw [he] at hp
  exact (not_lt.mpr (mul_nonpos_of_nonpos_of_nonneg h
    (mul_nonneg (mul_nonneg (cos_arctan_pos u).le (cos_arctan_pos v).le) (sq_nonneg _)))) hp

/-- Set p = tanh J, q = tanh a and t = tan |b|. The two arctangents
are the signed endpoint arguments in the edge message. -/
theorem shift_bound {p q t : ℝ} (hp : 0 ≤ p) (hp' : p < 1)
    (hq : -1 < q) (hq' : q < 1) (ht : 0 ≤ t) :
    0 ≤ arctan (t*(p+q)/(1+p*q)) + arctan (t*(p-q)/(1-p*q)) ∧
    arctan (t*(p+q)/(1+p*q)) + arctan (t*(p-q)/(1-p*q)) ≤ 2*arctan (p*t) := by
  have h₁ : 0 < 1+p*q := by nlinarith
  have h₂ : 0 < 1-p*q := by nlinarith
  have hq₂ : 0 < 1-q^2 := by nlinarith
  have hp₂ : 0 < 1-p^2 := by nlinarith
  constructor
  · rw [← neg_le_iff_add_nonneg, ← arctan_neg, arctan_le_arctan_iff, ← neg_div,
      div_le_div_iff₀ h₂ h₁]
    nlinarith only [mul_nonneg (mul_nonneg hp ht) hq₂.le]
  · apply atan_bound (mul_nonneg hp ht)
    have he :
        (t*(p+q)/(1+p*q)+t*(p-q)/(1-p*q))*(1-(p*t)^2)
         - 2*(p*t)*(1-t*(p+q)/(1+p*q)*(t*(p-q)/(1-p*q))) =
        -(2*t*p*q^2*(1-p^2)*(1+t^2))/((1+p*q)*(1-p*q)) := by
      field_simp
      ring
    rw [he]
    exact div_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr (by positivity))
      (mul_pos h₁ h₂).le

#print axioms average_bound
#print axioms increment
#print axioms increment_strict
#print axioms shift_bound
end FreePathTree
