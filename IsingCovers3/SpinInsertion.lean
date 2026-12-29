import Init

/-! Algebra for SpinInsertion.md.
    All derivatives below are scalar inputs to the chain and product rules.
    In the sign lemmas nonnegativity is represented by a cone. -/
namespace SpinInsertion
open Lean.Grind
variable {R : Type} [CommRing R]

-- FA = F_a, FZ = F_z, p = phi_J, r = phi_z, s = phi_JJ.
theorem implicitBoundary (FA FZ p r s : R)
    (hz : FZ+r*FA=0) (hjj : 2*p*FZ+s*FA=0) :
    (s-2*p*r)*FA=0 := by
  calc
    _ = (2*p*FZ+s*FA) - 2*p*(FZ+r*FA) := by grind
    _ = 0 := by rw [hz,hjj]; grind

-- U_JJ = U, U_aa = -U, U_Ja = U_z.
theorem numerator (U UA UZ p r : R) :
    U+2*p*UZ+p^2*(-U)+(2*p*r)*UA =
    (1-p^2)*U+2*p*(UZ+r*UA) := by grind

-- t = tan phi, w = tan z. Divide by the nonzero cosine product.
theorem quotient (q qj qjj qz p r t w : R) :
    (qjj-2*t*p*qj+(-p^2-2*t*p*r)*q) -
    ((1-p^2)*q+2*p*(qz+(-t*r-w)*q)) =
    (qjj-2*t*p*qj)-((1-2*p*w)*q+2*p*qz) := by grind

-- Sign test at a stationary point in J, including a one-sided maximum in z.
theorem maximum (nn : R → Prop)
    (add : ∀ a b, nn a → nn b → nn (a+b))
    (mul : ∀ a b, nn a → nn b → nn (a*b))
    {q qjj p w qz : R} (hq : nn q) (hp : nn (-p)) (hw : nn w)
    (hz : nn (-qz)) (hjj : nn (-qjj))
    (he : qjj=(1-2*p*w)*q+2*p*qz) :
    nn (-q) ∧ nn qjj := by
  have aux := add _ _ (mul _ _ hw hq) hz
  have term := mul _ _ hp aux
  have twice := add _ _ term term
  constructor
  · have h : -q = -qjj + ((-p)*(w*q+ -qz)+(-p)*(w*q+ -qz)) := by
      rw [he]
      grind
    rw [h]
    exact add _ _ hjj twice
  · have h : qjj = q + ((-p)*(w*q+ -qz)+(-p)*(w*q+ -qz)) := by
      rw [he]
      grind
    rw [h]
    exact add _ _ hq twice

-- The determinant of two trigonometric polynomials of degree one.
theorem eliminate (A B C D c s : R) (h : A*c+B*s=0) :
    B*(C*c+D*s)=(C*B-D*A)*c := by
  calc
    _ = (C*B-D*A)*c+D*(A*c+B*s) := by grind
    _ = _ := by rw [h]; grind

-- u,v are exp(J),exp(-J). The constant term has u*v=1.
theorem determinant (A B C D a b c d u v : R) :
    (C*u+c*v)*(B*u+b*v)-(D*u+d*v)*(A*u+a*v)=
       (C*B-D*A)*u^2+(C*b+c*B-D*a-d*A)*u*v+(c*b-d*a)*v^2 := by
  grind

-- x,y,z are the three summands at the equality point.
theorem tripleZero (x y z : R) (h0 : x+y+z=0)
    (h1 : 2*x-2*z=0) (h2 : 4*x+4*z=0) :
    8*x=0 ∧ 8*y=0 ∧ 8*z=0 := by
  have hx : 8*x = (4*x+4*z)+2*(2*x-2*z) := by grind
  have hy : 8*y = 8*(x+y+z)-2*(4*x+4*z) := by grind
  have hz : 8*z = (4*x+4*z)-2*(2*x-2*z) := by grind
  rw [hx,hy,hz,h0,h1,h2]
  grind

-- Difference of the two leaf tangents after multiplication by tanh J.
theorem leaf (x p : R) : p - x*(x*p)=(1-x)*(1+x)*p := by grind

#print axioms implicitBoundary
#print axioms numerator
#print axioms quotient
#print axioms maximum
#print axioms eliminate
#print axioms determinant
#print axioms tripleZero
#print axioms leaf
end SpinInsertion
