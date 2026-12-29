import Init

/-! Polynomial identities for RootSplitting.md. The graph inputs of the
    comparison (the deletion ratios and the current formula) are separate. -/
namespace RootSplitting
open Lean.Grind
variable {R : Type} [CommRing R]

theorem split_identity (a b c t M C : R) :
    (a+t*c)*(1+t*C) - (a+t*b)*(1+t*M*a*c) =
    t*((1-M*a^2)*c-(b-a*C)+t*c*(C-M*a*b)) := by grind

theorem monotone_left (a a' b t M : R) :
    (a'+t*b)*(1+t*M*a*b) - (a+t*b)*(1+t*M*a'*b) =
    (a'-a)*(1-t^2*M*b^2) := by grind

theorem monotone_right (a b b' t M : R) :
    (a+t*b')*(1+t*M*a*b) - (a+t*b)*(1+t*M*a*b') =
    t*(b'-b)*(1-M*a^2) := by grind

theorem exterior_gap (a b a' b' M t A L C B : R) :
    (t*A+t^2*B*L)*(1+t*C) - t*L*(1+t*M*(a*b'+b*a')+t^2*C*B) =
    t*((1+t*C)*(A-L)+t*L*((C-M*a*b)+(B-M*a'*b')+M*(a'-a)*(b'-b))) := by grind

theorem exterior_identity (a b a' b' M t k C B : R) :
    (1+t*C)*(b'-k)+t*k*((C-M*a*b)+(B-M*a'*b')+M*(a'-a)*(b'-b)) =
    (b-k)*(1+t*M*a*b')+(b'-b)*(1+t*M*k*a')+t*b'*(C-M*a*b)+t*k*(B-M*a'*b') := by
  grind

-- T is one component weight. p and z are the two reciprocal normalizers.
-- M represents 1-w. No sign assumption is made on M.
theorem exterior_contribution (pos : R → Prop)
    (add : ∀ a b, pos a → pos b → pos (a+b))
    (mul : ∀ a b, pos a → pos b → pos (a*b))
    {a b a' b' M t k C B T p z : R}
    (ht : pos t) (hb' : pos b') (hk : pos k) (hT : pos T) (hp : pos p) (hz : pos z)
    (hC : pos (C-M*a*b)) (hB : pos (B-M*a'*b'))
    (hbk : pos (b-k)) (hbb : pos (b'-b))
    (hf : pos ((1+t*M*a*b')*z))
    (hd : pos (T*(1+t*M*k*a')*z)) :
    pos (t*p*T*((1+t*C)*(b'-k)+t*k*((C-M*a*b)+(B-M*a'*b')+
      M*(a'-a)*(b'-b)))*z) := by
  rw [exterior_identity]
  have eq :
      t*p*T*((b-k)*(1+t*M*a*b')+(b'-b)*(1+t*M*k*a')+
        t*b'*(C-M*a*b)+t*k*(B-M*a'*b'))*z =
      t*p*((T*(b-k)*((1+t*M*a*b')*z)+(b'-b)*(T*(1+t*M*k*a')*z))+
           (T*z)*(t*b'*(C-M*a*b)+t*k*(B-M*a'*b'))) := by grind
  rw [eq]
  exact mul _ _ (mul _ _ ht hp)
    (add _ _ (add _ _ (mul _ _ (mul _ _ hT hbk) hf) (mul _ _ hbb hd))
      (mul _ _ (mul _ _ hT hz)
        (add _ _ (mul _ _ (mul _ _ ht hb') hC) (mul _ _ (mul _ _ ht hk) hB))))

#print axioms split_identity
#print axioms monotone_left
#print axioms monotone_right
#print axioms exterior_gap
#print axioms exterior_contribution
end RootSplitting
