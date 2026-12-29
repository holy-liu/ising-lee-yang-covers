import Init

/-!
Low-memory check of the coefficient induction in HighField.md.
The scalars range over an arbitrary linearly ordered commutative ring.
Inputs are the component expansion, the field derivative identity,
the logarithmic derivative of a ratio and two order-preserving integrations.
All series below are ordinary coefficient sequences.
-/
namespace HighField
open Lean.Grind Lean.Grind.OrderedRing

attribute [local instance] Semiring.natCast Ring.intCast
variable {R : Type} [CommRing R]
abbrev SeqR (R : Type) := Nat → R

def sumOn {I : Type} (l : List I) (f : I → R) : R :=
  l.foldr (fun i t => f i + t) 0

def conv (p q : SeqR R) (n : Nat) : R :=
  sumOn (List.range (n+1)) fun j => p j * q (n-j)

def LogPair (p b : SeqR R) : Prop :=
  p 0 = 1 ∧ ∀ n : Nat, ((n+1 : Nat) : R) * p (n+1) =
    sumOn (List.range (n+1)) fun j => p j * ((n-j+1 : Nat) : R) * b (n-j+1)

variable [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R]

def Pos (p : SeqR R) : Prop := ∀ n, 0 ≤ p n
def Through (n : Nat) (p : SeqR R) : Prop := ∀ j, j ≤ n → 0 ≤ p j

theorem sum_pos {I : Type} (l : List I) (f : I → R)
    (h : ∀ i, i ∈ l → 0 ≤ f i) : 0 ≤ sumOn l f := by
  induction l with
  | nil => unfold sumOn; simp
  | cons x xs ih =>
    have a := h x (by simp)
    have b := ih (fun j hj => h j (List.mem_cons_of_mem _ hj))
    change 0 ≤ f x + sumOn xs f
    grind

theorem unscale {n : Nat} {r : R} (hn : 0 < n) (h : 0 ≤ (n:R)*r) : 0 ≤ r := by
  have h' := pos_natCast_of_pos (R:=R) n hn
  have t := (mul_nonneg_iff.mp h)
  grind

theorem multiply {p q : SeqR R} {n : Nat} (hp : Through n p) (hq : Through n q) :
    Through n (conv p q) := by
  intro k hk
  unfold conv
  apply sum_pos
  intro j hj
  have t := List.mem_range.mp hj
  exact mul_nonneg (hp _ (by omega)) (hq _ (by omega))

omit [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R] in
theorem extend {n : Nat} {f : SeqR R} (hf : Through n f) (h : 0 ≤ f (n+1)) :
    Through (n+1) f := by
  intro k hk
  by_cases he : k = n+1
  · rw [he]; exact h
  · exact hf k (by omega)

theorem ratio_step {p b : SeqR R} {n : Nat} (h : LogPair p b)
    (hp : Through n p) (hb : Through (n+1) b) : 0 ≤ p (n+1) := by
  apply unscale (Nat.succ_pos n)
  rw [h.2]
  apply sum_pos
  intro j hj
  have t := List.mem_range.mp hj
  exact mul_nonneg (mul_nonneg (hp _ (by omega)) natCast_nonneg) (hb _ (by omega))

/-- H holds the nonnegative weights and all but the initial factor of w.
    The sets of indices may encode all graphs and all couplings at once. -/
theorem component_induction {E A U V I : Type}
    (D : E → SeqR R) (L : A → SeqR R) (P K : U → SeqR R) (g : V → SeqR R)
    (terms : A → List I) (H : A → I → SeqR R)
    (pi : A → I → U) (gi : A → I → V) (roots : E → List A)
    (hD : ∀ e, D e 0 = 0) (hL0 : ∀ a, L a 0 = 0)
    (hg : ∀ x, g x 0 = 1) (hK : ∀ u, K u 0 = 0)
    (hP : ∀ u, LogPair (P u) (K u))
    (hH : ∀ a i, i ∈ terms a → Pos (H a i))
    (hL : ∀ a n, L a (n+1) = sumOn (terms a) (fun i =>
      conv (conv (H a i) (conv (P (pi a i)) (P (pi a i)))) (g (gi a i)) n))
    (hsum : ∀ e n, ((2*(n+1) : Nat):R) * D e (n+1) =
      sumOn (roots e) (fun a => L a (n+1)))
    (integralD : ∀ n, (∀ e, 0 ≤ D e (n+1)) → ∀ u, 0 ≤ K u (n+1))
    (integralL : ∀ n, (∀ a, 0 ≤ L a (n+1)) → ∀ x, 0 ≤ g x (n+1)) :
    (∀ e, Pos (D e)) ∧ (∀ a, Pos (L a)) ∧
    (∀ u, Pos (P u)) ∧ (∀ x, Pos (g x)) := by
  have key : ∀ n, (∀ e, Through n (D e)) ∧ (∀ a, Through n (L a)) ∧
      (∀ u, Through n (K u)) ∧ (∀ u, Through n (P u)) ∧
      (∀ x, Through n (g x)) := by
    intro n
    induction n with
    | zero =>
      refine ⟨?_,?_,?_,?_,?_⟩
      · intro e j hj
        rw [Nat.eq_zero_of_le_zero hj,hD]; exact Std.le_refl _
      · intro a j hj
        rw [Nat.eq_zero_of_le_zero hj,hL0]; exact Std.le_refl _
      · intro u j hj
        rw [Nat.eq_zero_of_le_zero hj,hK]; exact Std.le_refl _
      · intro u j hj
        rw [Nat.eq_zero_of_le_zero hj,(hP u).1]
        exact zero_le_one
      · intro x j hj
        rw [Nat.eq_zero_of_le_zero hj,hg]
        exact zero_le_one
    | succ n ih =>
      obtain ⟨d,l,k,p,z⟩ := ih
      have ln : ∀ a, 0 ≤ L a (n+1) := by
        intro a
        rw [hL]
        apply sum_pos
        intro i hi
        have hh : Through n (H a i) := fun j _ => hH a i hi j
        exact (multiply (multiply hh (multiply (p _) (p _))) (z _)) n (Nat.le_refl _)
      have dn : ∀ e, 0 ≤ D e (n+1) := by
        intro e
        apply unscale (n:=2*(n+1)) (by omega)
        rw [hsum]
        exact sum_pos _ _ (fun a _ => ln a)
      have kn : ∀ u, Through (n+1) (K u) := fun u => extend (k u) (integralD n dn u)
      exact ⟨fun e => extend (d e) (dn e), fun a => extend (l a) (ln a), kn,
        fun u => extend (p u) (ratio_step (hP u) (p u) (kn u)),
        fun x => extend (z x) (integralL n ln x)⟩
  exact ⟨fun e n => (key n).1 e n (Nat.le_refl _), fun a n => (key n).2.1 a n (Nat.le_refl _),
    fun u n => (key n).2.2.2.1 u n (Nat.le_refl _), fun x n => (key n).2.2.2.2 x n (Nat.le_refl _)⟩

#print axioms component_induction
end HighField

