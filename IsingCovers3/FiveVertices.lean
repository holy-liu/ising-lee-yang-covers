import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-!
Scalar and finite-sum implications in FiveVertices.md.
Analytic facts about Ising correlations are external to this file.
-/
namespace FiveVertices
open Finset

theorem product_comparison {a b c d : ℝ} (ha : 0 ≤ a) (hc : 0 ≤ c)
    (hab : a ≤ b) (hcd : c ≤ d) : a*c ≤ b*d :=
  mul_le_mul hab hcd hc (ha.trans hab)

theorem lifted_loss {I K : Type} (s : Finset I) (f : I → Finset K)
    (w g : I → ℝ) (p : ℝ) (gamma factor : I → K → ℝ)
    (hp : 0 ≤ p) (hw : ∀ i ∈ s, 0 ≤ w i)
    (hgam : ∀ i ∈ s, ∀ j ∈ f i, 0 ≤ gamma i j)
    (hcomp : ∀ i ∈ s, g i ≤ ∑ j ∈ f i, gamma i j)
    (hrat : ∀ i ∈ s, ∀ j ∈ f i, p ≤ factor i j) :
    ∑ i ∈ s, w i * (g i * p) ≤
      ∑ i ∈ s, w i * ∑ j ∈ f i, gamma i j * factor i j := by
  refine sum_le_sum fun i hi => mul_le_mul_of_nonneg_left ?_ (hw i hi)
  apply le_trans (mul_le_mul_of_nonneg_right (hcomp i hi) hp)
  rw [sum_mul]
  exact sum_le_sum fun j hj => mul_le_mul_of_nonneg_left (hrat i hi j hj) (hgam i hi j hj)

theorem transfer {c₀ d₀ c d loss : ℝ} (h : d₀ ≤ c₀)
    (hbase : c₀ - c = loss) (hlift : loss ≤ d₀ - d) : d ≤ c := by linarith

theorem restore {s a b A B c C : ℝ}
    (hs : 0 ≤ s) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hx : a ≤ A) (hz : b ≤ B) (hc : C ≤ c)
    (hd : 0 < 1+s*C) :
    (a+s*b)/(1+s*c) ≤ (A+s*B)/(1+s*C) := by
  have hden := add_le_add_right (mul_le_mul_of_nonneg_left hc hs) (1:ℝ)
  exact div_le_div₀ (add_nonneg (ha.trans hx) (mul_nonneg hs (hb.trans hz)))
    (add_le_add hx (mul_le_mul_of_nonneg_left hz hs)) hd hden

def mix (a b p x y : ℝ) := (1-p)*a+p*b+p*(1-p)*x*y

theorem mix_difference (a b p x y l : ℝ) :
    mix a b ((1-l)*p+l) x y - ((1-l)*mix a b p x y + l*mix a b 1 x y) =
      l*(1-l)*(1-p)^2*x*y := by
  unfold mix
  ring

theorem exterior {a b p x y l : ℝ} (hl : 0 ≤ l) (hl' : l ≤ 1)
    (hx : 0 ≤ x) (hy : 0 ≤ y) :
    min (mix a b p x y) (mix a b 1 x y) ≤ mix a b ((1-l)*p+l) x y := by
  set m := min (mix a b p x y) (mix a b 1 x y)
  have hl0 := sub_nonneg.mpr hl'
  have h₁ := mul_le_mul_of_nonneg_left
    (show m ≤ mix a b p x y from min_le_left _ _) hl0
  have h₂ := mul_le_mul_of_nonneg_left
    (show m ≤ mix a b 1 x y from min_le_right _ _) hl
  have h₃ : 0 ≤ l*(1-l)*(1-p)^2*x*y := by positivity
  linarith only [h₁,h₂,h₃,mix_difference a b p x y l]

#print axioms lifted_loss
#print axioms transfer
#print axioms restore
#print axioms exterior
end FiveVertices
