import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.Linarith

/-! Scalar phase comparisons. The analytic identities for partition
functions and the zero-free hypotheses are external inputs. -/
open Real Finset Set
namespace PhaseLift
variable {I : Type}

theorem sin_backwards (s t : ℝ) (hs : 0 ≤ s) (hst : s ≤ t)
    (ht : t ≤ π) : Real.sin (s - t) ≤ 0 := by
  rw [← neg_sub t s, Real.sin_neg]
  exact neg_nonpos.mpr (Real.sin_nonneg_of_nonneg_of_le_pi
    (sub_nonneg.mpr hst) (by linarith))

theorem double_phase (s : Finset I) (a b r : ℝ)
    (theta w : I → ℝ)
    (ha : a < π / 2) (hb : 0 ≤ b) (hr : 0 < r)
    (hw : ∀ i ∈ s, 0 ≤ w i)
    (hd : ∀ i ∈ s, 0 ≤ theta i ∧ theta i ≤ b)
    (hid : 0 = r * Real.sin (b - 2 * a) +
      ∑ i ∈ s, w i * Real.sin (theta i - 2 * a)) :
    2 * a ≤ b := by
  by_contra! bad
  have hm : Real.sin (b - 2 * a) < 0 := by
    rw [← neg_sub (2*a) b, Real.sin_neg]
    exact neg_neg_of_pos (Real.sin_pos_of_pos_of_lt_pi (by linarith) (by linarith))
  have hsum : (∑ i ∈ s, w i * Real.sin (theta i - 2 * a)) ≤ 0 := by
    refine Finset.sum_nonpos ?_
    intro i hi
    exact mul_nonpos_of_nonneg_of_nonpos (hw i hi)
      (sin_backwards _ _ (hd i hi).1 (le_trans (hd i hi).2 bad.le) (by linarith))
  exact (add_neg_of_neg_of_nonpos (mul_neg_of_pos_of_neg hr hm) hsum).ne hid.symm

theorem no_negative_winding {f : ℝ → ℝ}
    (hf : ContinuousOn f (Icc 0 1)) (h0 : f 0 = 0)
    (hu : ∀ t ∈ Icc (0:ℝ) 1, 0 ≤ Real.sin (f t)) : 0 ≤ f 1 := by
  by_contra! hb
  let v := max (f 1) (-(π/2))
  have hv : v < 0 := max_lt hb (by linarith [Real.pi_pos])
  have hu' : v ∈ Icc (f 1) (f 0) := ⟨le_max_left _ _, by rw [h0]; exact hv.le⟩
  obtain ⟨t, ht, eq⟩ := intermediate_value_Icc' zero_le_one hf hu'
  have hs := hu t ht
  rw [eq] at hs
  have hpi : -(π/2) ≤ v := le_max_right _ _
  have hh := Real.sin_pos_of_pos_of_lt_pi (neg_pos.mpr hv) (by linarith [Real.pi_pos])
  rw [Real.sin_neg] at hh
  exact (not_lt.mpr hs) (neg_pos.mp hh)

theorem pinned_fibre (s : Finset I) (m : ℝ) (a g : ℝ)
    (n : I → ℝ) (b c : I → ℝ)
    (h : ∀ i ∈ s, n i * b i ≤ c i)
    (hp : g = m * a + ∑ i ∈ s, c i) :
    m * a + ∑ i ∈ s, n i * b i ≤ g := by
  rw [hp]
  exact add_le_add_right (Finset.sum_le_sum h) _

#print axioms double_phase
#print axioms no_negative_winding
#print axioms pinned_fibre
end PhaseLift
