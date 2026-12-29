import Init

/-!
The comparison for a single exceptional matching (HighField.md, Section 4).
The cone in an application consists of formal series whose coefficients are nonnegative.
Its two closure hypotheses concern addition and multiplication.
-/
namespace Matching
open Lean.Grind
variable {S : Type} [CommRing S]

theorem matching_identity (t C K B A L : S) :
    (t*A+t^2*B*L)*(1+t*C) - (1+2*t*K+t^2*B*C)*(t*L) =
    t*((A-L)*(1+t*C) + t*(C+B-2*K)*L) := by grind

theorem matching (pos : S → Prop)
    (add : ∀ a b, pos a → pos b → pos (a+b))
    (mul : ∀ a b, pos a → pos b → pos (a*b))
    {t C K B A L g y base u v : S}
    (ht : pos t) (hχ : pos (C-K)) (ha : pos (A-L)) (hl : pos L)
    (hb : B = C ∨ B = K)
    (hu : pos u) (hv : pos v)
    (huinv : (1+t*C)*u = 1)
    (hvinv : (1+2*t*K+t^2*B*C)*v = 1)
    (hy : y = g + (t*A+t^2*B*L)*v)
    (hg : base = g+t*L*u) :
    pos (y-base) := by
  have hbk : pos (C+B-2*K) := by
    rcases hb with h|h
    · rw [h,show C+C-2*K = (C-K)+(C-K) by grind]
      exact add _ _ hχ hχ
    · rw [h,show C+K-2*K = C-K by grind]
      exact hχ
  have eq : y-base = (t*v)*((A-L)+t*(C+B-2*K)*L*u) := by
    rw [hy,hg]
    calc
      _ = (t*A+t^2*B*L)*v*((1+t*C)*u) -
          (t*L)*u*((1+2*t*K+t^2*B*C)*v) := by rw [huinv,hvinv]; grind
      _ = ((t*A+t^2*B*L)*(1+t*C) -
          (1+2*t*K+t^2*B*C)*(t*L))*(u*v) := by grind
      _ = (t*v)*((A-L)*((1+t*C)*u)+t*(C+B-2*K)*L*u) := by
        rw [matching_identity]
        grind
      _ = _ := by rw [huinv]; grind
  rw [eq]
  exact mul _ _ (mul _ _ ht hv)
    (add _ _ ha (mul _ _ (mul _ _ (mul _ _ ht hbk) hl) hu))

#print axioms matching_identity
#print axioms matching
end Matching

