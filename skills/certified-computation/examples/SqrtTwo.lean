namespace VeryMath.SqrtTwo

def scale : Nat := 1000000
def lower : Nat := 1414213
def upper : Nat := 1414214
def target : Nat := 2 * scale * scale

theorem bounds :
    lower * lower < target ∧ target < upper * upper ∧ upper = lower + 1 := by
  decide

theorem noGridRoot (n : Nat) : n * n ≠ target := by
  by_cases h : n ≤ lower
  · exact Nat.ne_of_lt (Nat.lt_of_le_of_lt (Nat.mul_le_mul h h) bounds.1)
  · have hu : upper ≤ n := Nat.succ_le_of_lt (Nat.lt_of_not_ge h)
    exact Nat.ne_of_gt (Nat.lt_of_lt_of_le bounds.2.1 (Nat.mul_le_mul hu hu))

#print axioms bounds
#print axioms noGridRoot

end VeryMath.SqrtTwo
