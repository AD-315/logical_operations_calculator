"""
Test Cases for Logical Operations Application
Tests normal cases and edge cases
"""

from logical_operations import (
    logical_and, logical_or, logical_not, 
    implication, biconditional
)


# ========== NORMAL TEST CASES ==========

def test_case_1_both_true():
    """NORMAL TEST CASE 1: Both A and B are True"""
    print("\n" + "="*60)
    print("NORMAL TEST CASE 1: A=True, B=True")
    print("="*60)
    
    a, b = True, True
    
    # Test all operations
    assert logical_not(a) == False, "NOT True should be False"
    assert logical_not(b) == False, "NOT True should be False"
    assert logical_and(a, b) == True, "True AND True should be True"
    assert logical_or(a, b) == True, "True OR True should be True"
    assert implication(a, b) == True, "True → True should be True"
    assert biconditional(a, b) == True, "True ↔ True should be True"
    
    print(f"Input: A={a}, B={b}")
    print(f"NOT A = {logical_not(a)}")
    print(f"NOT B = {logical_not(b)}")
    print(f"A AND B = {logical_and(a, b)}")
    print(f"A OR B = {logical_or(a, b)}")
    print(f"A → B = {implication(a, b)}")
    print(f"A ↔ B = {biconditional(a, b)}")
    print("✓ All assertions passed!")


def test_case_2_both_false():
    """NORMAL TEST CASE 2: Both A and B are False"""
    print("\n" + "="*60)
    print("NORMAL TEST CASE 2: A=False, B=False")
    print("="*60)
    
    a, b = False, False
    
    # Test all operations
    assert logical_not(a) == True, "NOT False should be True"
    assert logical_not(b) == True, "NOT False should be True"
    assert logical_and(a, b) == False, "False AND False should be False"
    assert logical_or(a, b) == False, "False OR False should be False"
    assert implication(a, b) == True, "False → False should be True"
    assert biconditional(a, b) == True, "False ↔ False should be True"
    
    print(f"Input: A={a}, B={b}")
    print(f"NOT A = {logical_not(a)}")
    print(f"NOT B = {logical_not(b)}")
    print(f"A AND B = {logical_and(a, b)}")
    print(f"A OR B = {logical_or(a, b)}")
    print(f"A → B = {implication(a, b)}")
    print(f"A ↔ B = {biconditional(a, b)}")
    print("✓ All assertions passed!")


def test_case_3_mixed_values():
    """NORMAL TEST CASE 3: A=True, B=False"""
    print("\n" + "="*60)
    print("NORMAL TEST CASE 3: A=True, B=False")
    print("="*60)
    
    a, b = True, False
    
    # Test all operations
    assert logical_not(a) == False, "NOT True should be False"
    assert logical_not(b) == True, "NOT False should be True"
    assert logical_and(a, b) == False, "True AND False should be False"
    assert logical_or(a, b) == True, "True OR False should be True"
    assert implication(a, b) == False, "True → False should be False"
    assert biconditional(a, b) == False, "True ↔ False should be False"
    
    print(f"Input: A={a}, B={b}")
    print(f"NOT A = {logical_not(a)}")
    print(f"NOT B = {logical_not(b)}")
    print(f"A AND B = {logical_and(a, b)}")
    print(f"A OR B = {logical_or(a, b)}")
    print(f"A → B = {implication(a, b)}")
    print(f"A ↔ B = {biconditional(a, b)}")
    print("✓ All assertions passed!")
    print("Note: This is the only case where implication is False!")


# ========== EDGE TEST CASES ==========

def test_case_4_integer_inputs():
    """EDGE TEST CASE 4: Integer inputs (0 and 1)"""
    print("\n" + "="*60)
    print("EDGE TEST CASE 4: Integer Inputs (A=1, B=0)")
    print("="*60)
    
    # Using integers 1 and 0 (edge case for input types)
    a, b = bool(1), bool(0)  # Convert to boolean
    
    print(f"Original input: A=1, B=0")
    print(f"Converted to: A={a}, B={b}")
    
    # Test operations work with converted values
    assert logical_and(a, b) == False
    assert logical_or(a, b) == True
    assert implication(a, b) == False
    
    print(f"A AND B = {logical_and(a, b)}")
    print(f"A OR B = {logical_or(a, b)}")
    print(f"A → B = {implication(a, b)}")
    print("✓ Integer input handling works correctly!")


def test_case_5_implication_edge():
    """EDGE TEST CASE 5: Implication special cases"""
    print("\n" + "="*60)
    print("EDGE TEST CASE 5: Implication Truth Table Verification")
    print("="*60)
    
    # Implication is False ONLY when A=True and B=False
    test_cases = [
        (False, False, True),   # F → F = T
        (False, True, True),    # F → T = T
        (True, False, False),   # T → F = F (only false case)
        (True, True, True)      # T → T = T
    ]
    
    print("Verifying all implication cases:")
    for a, b, expected in test_cases:
        result = implication(a, b)
        assert result == expected, f"{a} → {b} should be {expected}"
        status = "✓" if result == expected else "✗"
        special = " (ONLY FALSE CASE)" if (a and not b) else ""
        print(f"  {status} {a} → {b} = {result}{special}")
    
    print("✓ All implication edge cases verified!")


def test_case_6_biconditional_edge():
    """EDGE TEST CASE 6: Biconditional special cases"""
    print("\n" + "="*60)
    print("EDGE TEST CASE 6: Biconditional Truth Table Verification")
    print("="*60)
    
    # Biconditional is True when both values are the same
    test_cases = [
        (False, False, True),   # Same values
        (False, True, False),   # Different values
        (True, False, False),   # Different values
        (True, True, True)      # Same values
    ]
    
    print("Verifying all biconditional cases:")
    for a, b, expected in test_cases:
        result = biconditional(a, b)
        assert result == expected, f"{a} ↔ {b} should be {expected}"
        status = "✓" if result == expected else "✗"
        note = " (same values)" if a == b else " (different values)"
        print(f"  {status} {a} ↔ {b} = {result}{note}")
    
    print("✓ All biconditional edge cases verified!")


# ========== RUN ALL TESTS ==========

def run_all_tests():
    """Execute all test cases"""
    print("\n" + "█"*60)
    print("LOGICAL OPERATIONS - TEST SUITE")
    print("█"*60)
    
    print("\n" + "─"*60)
    print("NORMAL TEST CASES (3)")
    print("─"*60)
    test_case_1_both_true()
    test_case_2_both_false()
    test_case_3_mixed_values()
    
    print("\n" + "─"*60)
    print("EDGE TEST CASES (3)")
    print("─"*60)
    test_case_4_integer_inputs()
    test_case_5_implication_edge()
    test_case_6_biconditional_edge()
    
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    print("Total Tests: 6")
    print("  - Normal Cases: 3 ✓")
    print("  - Edge Cases: 3 ✓")
    print("\n✅ ALL TESTS PASSED ✅")
    print("="*60 + "\n")


if __name__ == "__main__":
    run_all_tests()