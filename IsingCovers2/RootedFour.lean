import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp

/-!
Algebra of the rooted four-point certificate. The inputs are *normalized*
spin moments. Each complementary pair of pairs is written with the pair
through the distinguished vertex first. The analytic two-point theorem and
the graph enumeration are external to this module.
-/
namespace RootedFour

def block (m a b c d : ℝ) : ℝ := m * a * d + b * c - (m+1) * c * d
def residual (m a b c d : ℝ) : ℝ := (a-c) * (b-m*d)

theorem one_pair (m a b c d : ℝ) :
    a*b - c*d = block m a b c d + residual m a b c d := by
  unfold block residual
  ring

theorem residual_nonneg {m a b c d : ℝ} (hu : c ≤ a) (hv : m*d ≤ b) :
    0 ≤ residual m a b c d :=
  mul_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr hv)

theorem strict_four (m h g a b c d e f i j k l u v : ℝ)
    (h₁ : c ≤ a) (h₂ : m*d ≤ b) (h₃ : i ≤ e) (h₄ : m*j ≤ f)
    (h₅ : u ≤ k) (h₆ : m*v ≤ l)
    (cert : 0 < g - h + block m a b c d + block m e f i j + block m k l u v) :
    c*d + i*j + u*v - g < a*b + e*f + k*l - h := by
  linarith only [cert, one_pair m a b c d, one_pair m e f i j, one_pair m k l u v,
    residual_nonneg h₁ h₂, residual_nonneg h₃ h₄, residual_nonneg h₅ h₆]

theorem clear_block (m a b c d H G : ℝ) (hh : 0 < H) (hg : 0 < G) :
    H * G^2 * block m (a/H) (b/H) (c/G) (d/G)
      = G * (m*a*d + b*c) - (m+1)*H*c*d := by
  unfold block
  field_simp

#print axioms one_pair
#print axioms strict_four
#print axioms clear_block
end RootedFour
