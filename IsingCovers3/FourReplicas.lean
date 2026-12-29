import Init

/-! Finite character cancellation for FourReplicas.md.
    L lists the solutions of the homogeneous binary equations. We need
    only that left translations permute the list. The second affine copy
    has already been translated to L. The offset has been absorbed in q. -/
namespace FourReplicas
variable {G : Type}

def total (L : List G) (f : G → Int) : Int :=
  L.foldr (fun x s => f x + s) 0

theorem permTotal {L M : List G} (h : L.Perm M) (f : G → Int) :
    total L f = total M f := by
  induction h with
  | nil => rfl
  | cons x h ih =>
    change f x + _ = f x + _
    exact congrArg (f x + ·) ih
  | swap x y xs =>
    change f y + (f x + total xs f) = f x + (f y + total xs f)
    omega
  | trans h k ih ik => exact ih.trans ik

theorem translate {L : List G} {t : G → G} (ht : (L.map t).Perm L)
    (f : G → Int) (hf : ∀ x ∈ L, f (t x) = -f x) :
    total L f = 0 := by
  have aux : ∀ K : List G, (∀ x ∈ K, f (t x) = -f x) →
      total (K.map t) f = -total K f := by
    intro K
    induction K with
    | nil => simp [total]
    | cons x xs ih =>
      intro h
      have a := h x (by simp)
      have b := ih (fun y hy => h y (List.mem_cons_of_mem _ hy))
      change f (t x) + total (xs.map t) f = -(f x + total xs f)
      omega
  have a := aux L hf
  have b := permTotal ht f
  omega

theorem totalNonneg {L : List G} {f : G → Int}
    (hf : ∀ x ∈ L, 0 ≤ f x) : 0 ≤ total L f := by
  induction L with
  | nil => exact Int.le_refl _
  | cons x xs ih =>
    have a := hf x (by simp)
    have b := ih (fun y hy => hf y (List.mem_cons_of_mem _ hy))
    change 0 ≤ f x + total xs f
    omega

theorem negateRows {L : List G} {f g : G → Int}
    (h : ∀ y ∈ L, f y = -g y) : total L f = -total L g := by
  induction L with
  | nil => simp [total]
  | cons x xs ih =>
    have a := h x (by simp)
    have b := ih (fun y hy => h y (List.mem_cons_of_mem _ hy))
    change f x + total xs f = -(g x + total xs g)
    omega

theorem ofZero {x : Int} (h : x = 0) : 0 ≤ x := by omega

theorem characterSum (L : List G) (add : G → G → G)
    (closed : ∀ a ∈ L, (L.map (add a)).Perm L)
    (q : G → Int) (B : G → G → Int)
    (hq : ∀ x ∈ L, q x = 1 ∨ q x = -1)
    (hb : ∀ x ∈ L, ∀ y ∈ L, B x y = 1 ∨ B x y = -1)
    (sq : ∀ a ∈ L, ∀ x ∈ L, q (add a x) = q a * q x * B a x)
    (row : ∀ x ∈ L, ∀ a ∈ L, ∀ y ∈ L, B x (add a y) = B x a * B x y)
    (col : ∀ a ∈ L, ∀ x ∈ L, ∀ y ∈ L, B (add a x) y = B a y * B x y) :
    0 ≤ total L (fun x => total L (fun y => q x * B x y)) := by
  classical
  by_cases bad : ∃ a ∈ L, q a = -1 ∧ ∀ x ∈ L, B a x = 1
  · obtain ⟨a, ha, hqa, hba⟩ := bad
    apply ofZero
    apply translate (closed a ha)
    intro x hx
    apply negateRows
    intro y hy
    simp [sq a ha x hx, hqa, hba x hx, col a ha x hx y hy, hba y hy, Int.neg_mul]
  · apply totalNonneg
    intro x hx
    by_cases hx1 : ∀ y ∈ L, B x y = 1
    · have hqx : q x = 1 := (hq x hx).resolve_right
        (fun h => bad ⟨x,hx,h,hx1⟩)
      apply totalNonneg
      intro y hy
      simp [hqx,hx1 y hy]
    · have step : ∃ a ∈ L, B x a = -1 := by
        apply Classical.byContradiction
        intro hn
        exact hx1 (fun a ha => (hb x hx a ha).resolve_right
          (fun h => hn ⟨a,ha,h⟩))
      obtain ⟨a, ha, ham⟩ := step
      apply ofZero
      apply translate (closed a ha)
      intro y hy
      simp [row x hx a ha y hy, ham, Int.mul_neg]

#print axioms characterSum
end FourReplicas
