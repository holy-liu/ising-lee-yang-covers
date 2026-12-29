import Init
/- The arithmetic of the rooted two-factor induction in MinimalCumulants.md.
   Counts at different sites are kept separate. -/
namespace MinimalCumulants

def total {α : Type} (f : α → Nat) : List α → Nat
  | [] => 0
  | a::l => f a + total f l

structure Row where
  weight : Nat
  child : Nat

structure Term where
  a : Nat
  b : Nat
  rows : List Row

def base (t : Term) := t.a * t.b
def atSite (r : Row) := r.weight * r.child
def lifted (t : Term) := total atSite t.rows

def valid (t : Term) :=
  0 < t.a ∧ 0 < t.b ∧ t.a ≤ total Row.weight t.rows ∧
  ∀ r ∈ t.rows, 0 < r.weight ∧ t.b ≤ r.child

def tight (t : Term) :=
  t.a = total Row.weight t.rows ∧ ∀ r ∈ t.rows, t.b = r.child

theorem rows (b : Nat) (l : List Row)
    (h : ∀ r ∈ l, 0 < r.weight ∧ b ≤ r.child) :
    total Row.weight l * b ≤ total atSite l ∧
    (total Row.weight l * b = total atSite l ↔ ∀ r ∈ l, b = r.child) := by
  induction l with
  | nil => simp [total]
  | cons a l ih =>
    obtain ⟨ha, hb⟩ := h a (by simp)
    have hm := Nat.mul_le_mul_left a.weight hb
    have he : a.weight * b = a.weight * a.child ↔ b = a.child :=
      ⟨Nat.eq_of_mul_eq_mul_left ha, fun e => by rw [e]⟩
    obtain ⟨hl, heq⟩ := ih (fun r hr => h r (by simp [hr]))
    rw [List.forall_mem_cons, ← heq, ← he]
    simp only [total, Nat.add_mul, atSite] at *
    omega

theorem term (t : Term) (h : valid t) :
    base t ≤ lifted t ∧ (base t = lifted t ↔ tight t) := by
  obtain ⟨_, hb, ha, hh⟩ := h
  have hl := Nat.mul_le_mul_right t.b ha
  have he : t.a * t.b = total Row.weight t.rows * t.b ↔
      t.a = total Row.weight t.rows :=
    ⟨Nat.eq_of_mul_eq_mul_right hb, fun e => by rw [e]⟩
  obtain ⟨hn, heq⟩ := rows t.b t.rows hh
  unfold base lifted tight
  rw [← heq, ← he]
  omega

theorem sumTerms (l : List Term) (h : ∀ t ∈ l, valid t) :
    total base l ≤ total lifted l ∧
    (total base l = total lifted l ↔ ∀ t ∈ l, tight t) := by
  induction l with
  | nil => simp [total]
  | cons a l ih =>
    obtain ⟨ha, he⟩ := term a (h a (by simp))
    obtain ⟨hl, heq⟩ := ih (fun r hr => h r (by simp [hr]))
    rw [List.forall_mem_cons, ← he, ← heq]
    simp only [total]
    omega

-- Every valid split contributes positively on the base. The contribution
-- from sending the two selected occurrences to different sites is extra.
theorem comparison (l : List Term) (a : Term) (ha : a ∈ l)
    (h : ∀ t ∈ l, valid t) (extra : Nat) :
    0 < total base l ∧
    total base l ≤ total lifted l + extra ∧
    (total base l = total lifted l + extra ↔
      extra = 0 ∧ ∀ t ∈ l, tight t) := by
  have pos : 0 < total base l := by
    have aux (s : List Term) (hs : a ∈ s) : base a ≤ total base s := by
      induction s with
      | nil => simp at hs
      | cons r s ih =>
        rw [total]
        rcases List.mem_cons.mp hs with e | hm
        · rw [e]; omega
        · have := ih hm; omega
    have hp := Nat.mul_pos (h a ha).1 (h a ha).2.1
    exact Nat.lt_of_lt_of_le hp (aux l ha)
  obtain ⟨hx, he⟩ := sumTerms l h
  rw [← he]
  omega

#print axioms rows
#print axioms term
#print axioms sumTerms
#print axioms comparison
end MinimalCumulants
