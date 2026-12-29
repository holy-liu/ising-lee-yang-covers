import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith

/-!
Soundness of a recursive tensor test for nonnegativity on the unit cube.
The argument gives strict positivity if the raw sum is positive. No
particular graph, source counts or run of an external program is an axiom.
-/
namespace QuadraticTensor

inductive Tensor : ℕ → Type
  | leaf : ℤ → Tensor 0
  | node {n : ℕ} : Tensor n → Tensor n → Tensor n → Tensor (n+1)

open Tensor

def add : {n : ℕ} → Tensor n → Tensor n → Tensor n
  | 0, leaf a, leaf b => leaf (a+b)
  | _+1, node a b c, node x y z => node (add a x) (add b y) (add c z)

noncomputable def eval (x : ℕ → ℝ) : {n : ℕ} → Tensor n → ℝ
  | 0, leaf a => a
  | n+1, node u v w => eval x u + x n * eval x v + (x n)^2 * eval x w

def test : {n : ℕ} → Tensor n → Prop
  | 0, leaf a => 0 ≤ a
  | _+1, node u v w => test u ∧ test (add (add u u) v) ∧ test (add (add u v) w)

def raw : {n : ℕ} → Tensor n → Prop
  | 0, leaf a => 0 ≤ a
  | _+1, node u v w => raw u ∧ raw v ∧ raw w

theorem eval_add (x : ℕ → ℝ) {n : ℕ} (a b : Tensor n) :
    eval x (add a b) = eval x a + eval x b := by
  induction a with
  | leaf a => cases b with | leaf b => simp [eval,add]
  | node a' b' c ha hb hc =>
    cases b with
    | node d e f =>
      simp only [eval,add,ha,hb,hc]
      ring

theorem raw_add {n : ℕ} {a b : Tensor n} (ha : raw a) (hb : raw b) : raw (add a b) := by
  induction a with
  | leaf a =>
    cases b with
    | leaf b =>
      simp only [raw,add] at *
      exact add_nonneg ha hb
  | node u v w hu hv hw =>
    cases b with
    | node r s t =>
      simp only [raw,add] at *
      exact ⟨hu ha.1 hb.1, hv ha.2.1 hb.2.1, hw ha.2.2 hb.2.2⟩

theorem prune {n : ℕ} {a : Tensor n} (ha : raw a) : test a := by
  induction n with
  | zero => cases a; exact ha
  | succ n ih =>
    cases a with
    | node u v w =>
      simp only [raw] at ha
      exact ⟨ih ha.1, ih (raw_add (raw_add ha.1 ha.1) ha.2.1),
        ih (raw_add (raw_add ha.1 ha.2.1) ha.2.2)⟩

theorem step (x : ℕ → ℝ) {n : ℕ} (u v w : Tensor n) :
    eval x (node u v w) =
      (1-x n)^2 * eval x u + x n*(1-x n) * eval x (add (add u u) v)
        + (x n)^2 * eval x (add (add u v) w) := by
  simp only [eval,eval_add]
  ring

theorem sound (x : ℕ → ℝ) (hx : ∀ i, 0 < x i ∧ x i < 1)
    {n : ℕ} {a : Tensor n} (ha : test a) :
    0 ≤ eval x a ∧ (0 < eval (fun _ => 1) a → 0 < eval x a) := by
  induction n with
  | zero =>
    cases a with
    | leaf k =>
      simp only [test] at ha
      simp only [eval]
      exact ⟨by exact_mod_cast ha, id⟩
  | succ n ih =>
    cases a with
    | node u v w =>
      simp only [test] at ha
      have hu := (ih ha.1).1
      have hv := (ih ha.2.1).1
      have hw := ih ha.2.2
      have hpos : 0 < x n := (hx n).1
      have hleft : 0 < 1-x n := sub_pos.mpr (hx n).2
      have hprev := add_nonneg (mul_nonneg (sq_nonneg (1-x n)) hu)
        (mul_nonneg (mul_pos hpos hleft).le hv)
      rw [step]
      refine ⟨add_nonneg hprev (mul_nonneg (sq_nonneg _) hw.1), ?_⟩
      intro h
      apply add_pos_of_nonneg_of_pos hprev
      apply mul_pos (pow_pos hpos 2)
      apply hw.2
      simpa only [eval, eval_add, one_pow, one_mul] using h

#print axioms prune
#print axioms sound

end QuadraticTensor
