import FourPorts
/- Transfer reductions and the independent arm calculation from FivePorts.md. -/
namespace FivePorts
open Lean.Grind FourPorts
variable {R : Type} [CommRing R]

theorem arm (p q c z r : R) :
    (1+c)*(p+c*r)-(p+q)*(c+z*p*r) =
      (p-c*q)*(1-z*p*r)+r*(1+c)*(c-z*p*q) := by grind

theorem armCone (nn : R → Prop)
    (add : ∀ a b, nn a → nn b → nn (a+b))
    (mul : ∀ a b, nn a → nn b → nn (a*b))
    {p q c z r i j : R} (hi : (1+c)*i=1)
    (hr : nn r) (hl : nn (p-c*q)) (ht : nn (1-z*p*r))
    (hv : nn (c-z*p*q)) (hu : nn i) (hw : nn j) :
    nn (((p+c*r) - (p+q)*i*(c+z*p*r))*j) := by
  have he : (p+c*r) - (p+q)*i*(c+z*p*r) =
      (p-c*q)*(1-z*p*r)*i+r*(c-z*p*q) := by
    have hh := congrArg (fun w : R => w*i) (arm p q c z r)
    change ((1+c)*(p+c*r)-(p+q)*(c+z*p*r))*i = _ at hh
    calc
      _ = ((1+c)*(p+c*r)-(p+q)*(c+z*p*r))*i+(1-(1+c)*i)*(p+c*r) := by grind
      _ = _ := by
        rw [hh, hi]
        change ((p-c*q)*(1-z*p*r)+r*(1+c)*(c-z*p*q))*i+(1-1)*(p+c*r) = _
        calc
          _ = (p-c*q)*(1-z*p*r)*i+r*((1+c)*i)*(c-z*p*q) := by grind
          _ = _ := by rw [hi]; grind
  rw [he]
  exact mul _ _ (add _ _ (mul _ _ (mul _ _ hl ht) hu) (mul _ _ hr hv)) hw

variable (T : Mat R)
def k := a T + 3*b T

theorem combine (i j : Bool) :
    2*s i * ev T i j * T j i =
      (k T * s i + d T * s j) * T i i * T j j ∧
    2*s j * ev T i j * T j i =
      (k T * s j + d T * s i) * T i i * T j j := by
  cases i <;> cases j <;> simp [s,k,ev,joinAt,a,b,d] <;> grind

theorem bigK : k T = 2*h T-d T := by unfold k h d; grind

theorem twoEven (i : Bool) :
    joinAt T (ev T) T false i i = a T*k T*T i i ∧
    joinAt T (odd T) T true i i = a T*d T*T i i := by
  cases i <;> simp [k,ev,odd,joinAt,a,b,d] <;> grind

theorem longBegin (i j : Bool) :
    joinAt T (odd T) (ev T) false i j = d T * a T * s i * ev T i j ∧
    joinAt T (ev T) (odd T) false i j = d T * a T * s j * ev T i j := by
  cases i <;> cases j <;> simp [s,ev,odd,joinAt,a,b,d] <;> grind

theorem longMiddle (i j : Bool) :
    joinAt T (ev T) (ev T) true i j = d T * a T * odd T i j ∧
    joinAt T (odd T) (odd T) true i j = d T * a T * odd T i j := by
  cases i <;> cases j <;> simp [ev,odd,joinAt,a,b,d] <;> grind

def four (b₁ b₂ b₃ b₄ : Bool) : Mat R :=
  joinAt T (joinAt T T T b₁)
    (joinAt T (joinAt T T T b₃) T b₄) b₂

theorem word0001 (i : Bool) :
    four T false false false true i i =
      d T*a T*a T*k T*s i*T i i := by
  cases i <;> simp [four,s,joinAt,k,d,a,b] <;> grind

theorem word1000 (i : Bool) :
    four T true false false false i i =
      d T*a T*a T*k T*s i*T i i := by
  cases i <;> simp [four,s,joinAt,k,d,a,b] <;> grind

theorem word0010 (i : Bool) :
    four T false false true false i i =
      d T*a T*a T*d T*s i*T i i := by
  cases i <;> simp [four,s,joinAt,d,a,b] <;> grind

theorem word0100 (i : Bool) :
    four T false true false false i i =
      d T*a T*a T*d T*s i*T i i := by
  cases i <;> simp [four,s,joinAt,d,a,b] <;> grind

theorem word1110 (i : Bool) :
    four T true true true false i i =
      d T*a T*a T*d T*s i*T i i := by
  cases i <;> simp [four,s,joinAt,d,a,b] <;> grind

theorem word1011 (i : Bool) :
    four T true false true true i i =
      d T*a T*a T*d T*s i*T i i := by
  cases i <;> simp [four,s,joinAt,d,a,b] <;> grind

theorem word1101 (i : Bool) :
    four T true true false true i i =
      d T*a T*a T*d T*s i*T i i := by
  cases i <;> simp [four,s,joinAt,d,a,b] <;> grind

theorem word0111 (i : Bool) :
    four T false true true true i i =
      d T*a T*a T*d T*s i*T i i := by
  cases i <;> simp [four,s,joinAt,d,a,b] <;> grind

#print axioms arm
#print axioms armCone
#print axioms combine
#print axioms bigK
#print axioms twoEven
#print axioms longBegin
#print axioms longMiddle
#print axioms word0001
#print axioms word1000
#print axioms word0010
#print axioms word0100
#print axioms word1110
#print axioms word1011
#print axioms word1101
#print axioms word0111
end FivePorts
