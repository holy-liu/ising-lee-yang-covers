import Init

/- Double counting in ConnectedCurrents.md.
   The graph inputs are the inequalities for the number of compatible
   circuit systems. The lists need no ordering assumptions. -/
namespace ConnectedCurrents

structure LiftCount where
  circuits : Nat
  mass : Nat

def total (f : LiftCount → Nat) : List LiftCount → Nat
  | [] => 0
  | a::l => f a + total f l

def bound (B T : Nat) (x : LiftCount) :=
  x.circuits * B ≤ x.mass * T

def tight (B T : Nat) (x : LiftCount) :=
  x.circuits * B = x.mass * T

variable (B T : Nat)

theorem sumBound (l : List LiftCount)
    (h : ∀ x ∈ l, bound B T x) :
    total LiftCount.circuits l * B ≤ total LiftCount.mass l * T := by
  induction l with
  | nil => simp [total]
  | cons a l ih =>
    simp only [total, Nat.add_mul]
    exact Nat.add_le_add (h a (by simp)) (ih (fun x hx => h x (by simp [hx])))

theorem sumTight (l : List LiftCount)
    (h : ∀ x ∈ l, bound B T x) :
    total LiftCount.circuits l * B = total LiftCount.mass l * T ↔
    ∀ x ∈ l, tight B T x := by
  induction l with
  | nil => simp [total]
  | cons a l ih =>
    have ha : a.circuits * B ≤ a.mass * T := h a (by simp)
    have hl : ∀ x ∈ l, bound B T x := fun x hx => h x (by simp [hx])
    have hb := sumBound B T l hl
    rw [List.forall_mem_cons, ← ih hl]
    simp only [total, tight, Nat.add_mul]
    omega

theorem rooted (l : List LiftCount) (ht : 0 < T)
    (cover : T ≤ total LiftCount.circuits l)
    (h : ∀ x ∈ l, bound B T x) :
    B ≤ total LiftCount.mass l := by
  have h1 := Nat.mul_le_mul_right B cover
  rw [Nat.mul_comm T B] at h1
  exact Nat.le_of_mul_le_mul_right (Nat.le_trans h1 (sumBound B T l h)) ht

theorem equality (l : List LiftCount) (hb : 0 < B) (ht : 0 < T)
    (cover : T ≤ total LiftCount.circuits l)
    (h : ∀ x ∈ l, bound B T x) :
    B = total LiftCount.mass l ↔
    T = total LiftCount.circuits l ∧ ∀ x ∈ l, tight B T x := by
  rw [← sumTight B T l h]
  constructor
  · intro he
    have h1 := sumBound B T l h
    rw [← he, Nat.mul_comm B T] at h1
    have h2 := Nat.le_antisymm cover (Nat.le_of_mul_le_mul_right h1 hb)
    refine ⟨h2, ?_⟩
    rw [← he, ← h2, Nat.mul_comm]
  · rintro ⟨hc, hs⟩
    rw [← hc, Nat.mul_comm T B] at hs
    exact Nat.eq_of_mul_eq_mul_right ht hs

-- Local multiplicity in merging vertices of degrees 2p and 2q.
theorem merge (p q : Nat) (hp : 0 < p) (hq : 0 < q) :
    2 ≤ 1+p*q ∧ (1+p*q = 2 ↔ p = 1 ∧ q = 1) := by
  have h1 := Nat.mul_le_mul_left p hq
  have h2 := Nat.mul_le_mul_right q hp
  simp only [Nat.mul_one, Nat.one_mul] at h1 h2
  constructor
  · omega
  · constructor
    · intro he
      omega
    · rintro ⟨rfl,rfl⟩
      rfl

-- Multiplication of the local inequalities along an identification chain.
def twiceChain : List Nat → Nat → Prop
  | [], _ => True
  | a::l, t => 2*t ≤ a ∧ twiceChain l a

def lastCount : List Nat → Nat → Nat
  | [], t => t
  | a::l, _ => lastCount l a

theorem chainBound (l : List Nat) (t : Nat) (h : twiceChain l t) :
    2^l.length * t ≤ lastCount l t := by
  induction l generalizing t with
  | nil => simp [lastCount]
  | cons a l ih =>
    simp only [twiceChain] at h
    rw [List.length_cons, Nat.pow_succ, Nat.mul_assoc, lastCount]
    exact Nat.le_trans (Nat.mul_le_mul_left _ h.1) (ih a h.2)

#print axioms sumBound
#print axioms sumTight
#print axioms rooted
#print axioms equality
#print axioms merge
#print axioms chainBound
end ConnectedCurrents
