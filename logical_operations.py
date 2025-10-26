"""
Logical Operations Application

This program evaluates logical operations and generates truth tables.
"""


# ========== LOGICAL OPERATIONS FUNCTIONS ==========

def logical_and(a, b):
    """Conjunction: A AND B"""
    return a and b


def logical_or(a, b):
    """Disjunction: A OR B"""
    return a or b


def logical_not(a):
    """Negation: NOT A"""
    return not a


def implication(a, b):
    """Implication: IF A THEN B (A → B)"""
    return (not a) or b


def biconditional(a, b):
    """Biconditional: A IF AND ONLY IF B (A ↔ B)"""
    return a == b


# ========== USER INPUT FUNCTION ==========

def get_boolean_input(prompt):
    """
    Get boolean input from user.
    Accepts: 0, 1, true, false (case insensitive)
    """
    while True:
        user_input = input(prompt).strip().lower()
        
        if user_input in ['0', 'false', 'f']:
            return False
        elif user_input in ['1', 'true', 't']:
            return True
        else:
            print("Invalid input! Please enter: 0, 1, true, or false")


# ========== EVALUATE OPERATIONS ==========

def evaluate_operations(a, b):
    """Evaluate all logical operations for given A and B"""
    print("\n" + "="*60)
    print("RESULTS FOR YOUR INPUT")
    print("="*60)
    print(f"\nInput Values:")
    print(f"  A = {a} ({int(a)})")
    print(f"  B = {b} ({int(b)})")
    
    print(f"\nLogical Operations:")
    print(f"  NOT A           = {logical_not(a)} ({int(logical_not(a))})")
    print(f"  NOT B           = {logical_not(b)} ({int(logical_not(b))})")
    print(f"  A AND B         = {logical_and(a, b)} ({int(logical_and(a, b))})")
    print(f"  A OR B          = {logical_or(a, b)} ({int(logical_or(a, b))})")
    print(f"  A → B (IF-THEN) = {implication(a, b)} ({int(implication(a, b))})")
    print(f"  A ↔ B (IFF)     = {biconditional(a, b)} ({int(biconditional(a, b))})")
    print("="*60 + "\n")


# ========== TRUTH TABLE GENERATION ==========

def generate_truth_table():
    """Generate and display complete truth table"""
    print("\n" + "="*70)
    print("COMPLETE TRUTH TABLE")
    print("="*70)
    print("\nAll possible combinations of A and B:\n")
    
    # Header
    print("| A | B | NOT A | NOT B | AND | OR | A→B | A↔B |")
    print("|---|---|-------|-------|-----|----|----|-----|")
    
    # All combinations
    combinations = [
        (False, False),
        (False, True),
        (True, False),
        (True, True)
    ]
    
    for a, b in combinations:
        not_a = logical_not(a)
        not_b = logical_not(b)
        and_result = logical_and(a, b)
        or_result = logical_or(a, b)
        impl_result = implication(a, b)
        bicond_result = biconditional(a, b)
        
        print(f"| {int(a)} | {int(b)} |   {int(not_a)}   |   {int(not_b)}   |  {int(and_result)}  | {int(or_result)}  | {int(impl_result)}  |  {int(bicond_result)}  |")
    
    print("\nLegend: 0 = False, 1 = True")
    print("        → = Implication (IF...THEN)")
    print("        ↔ = Biconditional (IF AND ONLY IF)")
    print("="*70 + "\n")


# ========== MAIN MENU ==========

def main_menu():
    """Display main menu and handle user choices"""
    print("\n" + "="*60)
    print("LOGICAL OPERATIONS CALCULATOR")
    print("="*60)
    print("\nMenu:")
    print("  1. Evaluate operations for specific A and B")
    print("  2. Display complete truth table")
    print("  3. Exit")
    print("="*60)


def main():
    """Main program loop"""
    print("\n" + "*"*60)
    print("Welcome to Logical Operations Calculator!")
    print("*"*60)
    
    while True:
        main_menu()
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            print("\n--- Evaluate Logical Operations ---")
            a = get_boolean_input("Enter value for A (0/1 or true/false): ")
            b = get_boolean_input("Enter value for B (0/1 or true/false): ")
            evaluate_operations(a, b)
            
        elif choice == '2':
            generate_truth_table()
            
        elif choice == '3':
            print("\nThank you for using Logical Operations Calculator!")
            print("Goodbye!\n")
            break
            
        else:
            print("\nInvalid choice! Please enter 1, 2, or 3.\n")
        
        # Pause before showing menu again
        if choice in ['1', '2']:
            input("Press Enter to continue...")


if __name__ == "__main__":
    main()