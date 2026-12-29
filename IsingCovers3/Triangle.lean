import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
Polynomial part of the two-hub lower bound in Triangle.md.
The variables c,r correspond to exp(-2w), exp(-2h) respectively.
The final statement has been multiplied by c*X to remove divisions.
No distributional statements are assumed as Lean axioms.
-/
namespace TriangleResponse

def P (X Y c r V : ℝ) : ℝ := 1 + c*X + r*Y + V
def Q (X Y c r : ℝ) : ℝ := (1+X*Y)*(1+c*r)+(X+Y)*(c+r)

lemma twoP {X Y c r V : ℝ}
    (hX : 0 ≤ X) (hX1 : X ≤ 1) (hY : 0 ≤ Y) (hY1 : Y ≤ 1)
    (hc : 0 ≤ c) (hc1 : c ≤ 1) (hr : 0 ≤ r) (hr1 : r ≤ 1)
    (hV : X*Y ≤ V) : Q X Y c r ≤ 2*P X Y c r V := by
  have h₁ := sub_nonneg.mpr hX1
  have h₂ := sub_nonneg.mpr hY1
  have h₃ := sub_nonneg.mpr hc1
  have h₄ := sub_nonneg.mpr hr1
  have h₅ := sub_nonneg.mpr hV
  have h₆ : 0 ≤ 1-c*r := by nlinarith
  apply sub_nonneg.mp
  rw [show 2*P X Y c r V - Q X Y c r =
     2*(V-X*Y)+(1-c*r)*((1-X)*(1-Y))+
     (1+c)*(1-r)*X+(1-c)*(1+r)*Y by unfold P Q; ring]
  positivity

lemma gap {X Y c r V : ℝ}
    (hX1 : X ≤ 1) (hY : 0 ≤ Y)
    (hc1 : c ≤ 1) (hr : 0 ≤ r) (hr1 : r ≤ 1)
    (hV : X*Y ≤ V) (hrV : c*X*Y ≤ r*V) :
    Q X Y c r - (1+r)*P X Y c r V ≤ Y*(1-X)*c*(1-r^2) := by
  have h₁ := sub_nonneg.mpr hX1
  have h₂ := sub_nonneg.mpr hc1
  have h₃ := sub_nonneg.mpr hr1
  have h₄ := sub_nonneg.mpr hV
  have h₅ := sub_nonneg.mpr hrV
  apply sub_nonneg.mp
  rw [show Y*(1-X)*c*(1-r^2) - (Q X Y c r - (1+r)*P X Y c r V) =
     r*(1-c)*(1-X)*(1+Y*r) + (1+r)*((1-r)*(V-X*Y)+(r*V-c*X*Y))
     by unfold P Q; ring]
  positivity

lemma four_cX {X Y c r V : ℝ} (hX : 0 ≤ X) (hY : 0 ≤ Y)
    (hc : 0 ≤ c) (hc1 : c ≤ 1) (hr : 0 ≤ r) (hV : 0 ≤ V) :
    4*c*X ≤ (1+X)*P X Y c r V := by
  have h := sub_nonneg.mpr hc1
  apply sub_nonneg.mp
  rw [show (1+X)*P X Y c r V - 4*c*X =
    (1-c)*(1+X)+c*(1-X)^2+(1+X)*(r*Y+V) by unfold P; ring]
  positivity

lemma square_gap {X Y c r p q : ℝ}
    (hX : 0 ≤ X) (hX1 : X ≤ 1) (hY : 0 ≤ Y)
    (hc : 0 ≤ c) (hr : 0 ≤ r) (hr1 : r ≤ 1)
    (hp : 0 ≤ p) (hq : 0 ≤ q)
    (h2 : q ≤ 2*p) (h4 : 4*c*X ≤ (1+X)*p)
    (hg : q-(1+r)*p ≤ Y*(1-X)*c*(1-r^2)) :
    X*(q^2-(1+r)^2*p^2) ≤ (1-X^2)*Y*(1-r^2)*p^2 := by
  have h₁ := sub_nonneg.mpr hX1
  have h₂ : 0 ≤ 1-r^2 := by nlinarith
  have hsum : q+(1+r)*p ≤ 4*p := by nlinarith
  calc
    _ = X*((q-(1+r)*p)*(q+(1+r)*p)) := by ring
    _ ≤ X*(Y*(1-X)*c*(1-r^2)*(q+(1+r)*p)) :=
      mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right hg (by positivity)) hX
    _ ≤ X*(Y*(1-X)*c*(1-r^2)*(4*p)) :=
      mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hsum (by positivity)) hX
    _ = (4*c*X)*(Y*(1-X)*(1-r^2)*p) := by ring
    _ ≤ ((1+X)*p)*(Y*(1-X)*(1-r^2)*p) :=
      mul_le_mul_of_nonneg_right h4 (by positivity)
    _ = _ := by ring

theorem response {X Y y c r V : ℝ}
    (hX : 0 ≤ X) (hX1 : X ≤ 1) (hY : 0 ≤ Y) (hYy : Y ≤ y) (hy1 : y ≤ 1)
    (hc : 0 ≤ c) (hc1 : c ≤ 1) (hr : 0 ≤ r) (hr1 : r ≤ 1)
    (hV : X*Y ≤ V) (hrV : c*X*Y ≤ r*V) :
    c*X*(1-y^2)*(Q X Y c r)^2 ≤
    (P X Y c r V)^2 *
      (X*(1-Y^2)*(1+r*c)*(c+r)+c*(1-X^2)*Y*(1-r^2)) := by
  have hv := le_trans (mul_nonneg hX hY) hV
  have hy := le_trans hY hYy
  have hY1 := le_trans hYy hy1
  have hp : 0 ≤ P X Y c r V := by unfold P; positivity
  have hq : 0 ≤ Q X Y c r := by unfold Q; positivity
  have h := square_gap hX hX1 hY hc hr hr1 hp hq
    (twoP hX hX1 hY hY1 hc hc1 hr hr1 hV) (four_cX hX hY hc hc1 hr hv)
    (gap hX1 hY hc1 hr hr1 hV hrV)
  set p := P X Y c r V
  set q := Q X Y c r
  have hy2 : 0 ≤ 1-y^2 := by nlinarith
  have hY2 : 0 ≤ 1-Y^2 := by nlinarith
  have hxy : 1-y^2 ≤ 1-Y^2 := by nlinarith
  have hx2 : 0 ≤ 1-X^2 := by nlinarith
  have hr2 : 0 ≤ 1-r^2 := by nlinarith
  have hsum : c*(1+r)^2 ≤ (1+r*c)*(c+r) := by
    have : 0 ≤ r*(1-c)^2 := by positivity
    linarith only [this]
  have hleft := mul_le_mul_of_nonneg_left h (mul_nonneg hc hy2)
  have hmain := mul_le_mul_of_nonneg_right
    (mul_le_mul hxy hsum (by positivity) hY2) (show 0 ≤ X*p^2 by positivity)
  have hrem : 0 ≤ c*y^2*(1-X^2)*Y*(1-r^2)*p^2 := by positivity
  linarith only [hleft,hmain,hrem]

theorem two_hubs {x y a b c r : ℝ}
    (hx : 0 ≤ x) (hx1 : x ≤ 1) (hy : 0 ≤ y) (hy1 : y ≤ 1)
    (ha : 0 ≤ a) (ha1 : a ≤ 1) (hb : 0 ≤ b) (hb1 : b ≤ 1)
    (hc : 0 ≤ c) (hc1 : c ≤ 1) (hr : 0 ≤ r) (hr1 : r ≤ 1)
    (hmatch : a*c = b*r) :
    let X := x*a
    let Y := y*b
    c*X*(1-y^2)*(Q X Y c r)^2 ≤
    (P X Y c r (x*y))^2 *
      (X*(1-Y^2)*(1+r*c)*(c+r)+c*(1-X^2)*Y*(1-r^2)) := by
  dsimp
  have hxa : x*a ≤ x := by nlinarith
  have hyb : y*b ≤ y := by nlinarith
  refine response (by positivity) (hxa.trans hx1) (by positivity) hyb hy1
    hc hc1 hr hr1 (mul_le_mul hxa hyb (by positivity) hx) ?_
  calc
    _ = (a*c)*b*(x*y) := by ring
    _ = (b^2)*(r*(x*y)) := by rw [hmatch]; ring
    _ ≤ 1*(r*(x*y)) := mul_le_mul_of_nonneg_right (by nlinarith) (by positivity)
    _ = _ := one_mul _

#print axioms response
#print axioms two_hubs

end TriangleResponse

