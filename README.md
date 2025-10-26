# Logical Operations Calculator

**AD 315 - Discrete Mathematics Assignment**

A simple Python application that evaluates logical operations and generates truth tables.

## Features

- ✅ Evaluates 5 logical operations: AND, OR, NOT, Implication, Biconditional
- ✅ Accepts user input for values A and B
- ✅ Displays results of all operations
- ✅ Generates complete truth table
- ✅ **Two user interfaces**: Terminal AND Web
- ✅ Includes 6 test cases (3 normal + 3 edge)

## Requirements

- Python 3.x (for terminal version)
- Any modern web browser (for web version)
- No external libraries needed

## Files

1. `logical_operations.py` - Terminal program
2. `logical_operations_web.html` - Web interface
3. `test_logical_operations.py` - Test cases
4. `README.md` - This file

## How to Run

### Option 1: Terminal Interface

```bash
python logical_operations.py
```

### Option 2: Web Interface

Simply open `logical_operations_web.html` in any web browser:
- Double-click the file, or
- Right-click → Open with → Browser, or
- Drag and drop into browser window

No server needed - it runs completely in your browser!

### Run Tests

```bash
python test_logical_operations.py
```

## Usage Example

### Terminal Interface

```
============================================================
LOGICAL OPERATIONS CALCULATOR
============================================================

Menu:
  1. Evaluate operations for specific A and B
  2. Display complete truth table
  3. Exit
============================================================

Enter your choice (1-3): 1

--- Evaluate Logical Operations ---
Enter value for A (0/1 or true/false): true
Enter value for B (0/1 or true/false): false

============================================================
RESULTS FOR YOUR INPUT
============================================================

Input Values:
  A = True (1)
  B = False (0)

Logical Operations:
  NOT A           = False (0)
  NOT B           = True (1)
  A AND B         = False (0)
  A OR B          = True (1)
  A → B (IF-THEN) = False (0)
  A ↔ B (IFF)     = False (0)
============================================================
```

### Web Interface

The web interface provides:
- **Radio buttons** for selecting A and B values (True/False)
- **Two buttons**: 
  - "Evaluate Operations" - Shows results for selected values
  - "Show Truth Table" - Displays complete truth table
- **Color-coded results**: Green for True, Red for False
- **Responsive design**: Works on desktop, tablet, and mobile
- **No installation required**: Just open the HTML file!

## Truth Table Example

```
======================================================================
COMPLETE TRUTH TABLE
======================================================================

All possible combinations of A and B:

| A | B | NOT A | NOT B | AND | OR | A→B | A↔B |
|---|---|-------|-------|-----|----|----|-----|
| 0 | 0 |   1   |   1   |  0  | 0  | 1  |  1  |
| 0 | 1 |   1   |   0   |  0  | 1  | 1  |  0  |
| 1 | 0 |   0   |   1   |  0  | 1  | 0  |  0  |
| 1 | 1 |   0   |   0   |  1  | 1  | 1  |  1  |

Legend: 0 = False, 1 = True
        → = Implication (IF...THEN)
        ↔ = Biconditional (IF AND ONLY IF)
======================================================================
```

## Logical Operations Explained

### 1. AND (Conjunction)
- Returns True only when both A and B are True
- Example: `True AND True = True`

### 2. OR (Disjunction)
- Returns True when at least one of A or B is True
- Example: `True OR False = True`

### 3. NOT (Negation)
- Returns the opposite value
- Example: `NOT True = False`

### 4. Implication (→)
- "IF A THEN B"
- False only when A is True and B is False
- Example: `True → False = False`

### 5. Biconditional (↔)
- "A IF AND ONLY IF B"
- True when both values are the same
- Example: `True ↔ True = True`

## Test Cases

### Normal Test Cases (3)

1. **Test Case 1**: A=True, B=True
   - Tests when both values are true
   
2. **Test Case 2**: A=False, B=False
   - Tests when both values are false
   
3. **Test Case 3**: A=True, B=False
   - Tests mixed values (critical for implication)

### Edge Test Cases (3)

4. **Test Case 4**: Integer inputs (1, 0)
   - Tests input type handling
   
5. **Test Case 5**: Implication verification
   - Verifies all 4 cases, especially the only false case
   
6. **Test Case 6**: Biconditional verification
   - Verifies same vs different value behavior

## Assignment Requirements Met

✅ **Logical Operations**: All 5 operations implemented (AND, OR, NOT, →, ↔)

✅ **User Input**: Both interfaces accept A and B as boolean or 0/1

✅ **Display Results**: Shows all operation results clearly

✅ **Truth Table**: Generates complete table with all 4 combinations

✅ **User Interface**: 
   - Terminal interface with menu system
   - Web interface with visual buttons and radio selections

✅ **Test Cases**: 3 normal cases + 3 edge cases, all passing

## Quick Start

### For Terminal:
1. Download the files
2. Open terminal/command prompt
3. Navigate to the folder
4. Run: `python logical_operations.py`
5. Follow the menu options

### For Web:
1. Download the files
2. Double-click `logical_operations_web.html`
3. Select values using radio buttons
4. Click buttons to see results or truth table

### For Testing:
1. Run: `python test_logical_operations.py`
2. See all 6 tests pass!

## Test Results

```
████████████████████████████████████████████████████████████
LOGICAL OPERATIONS - TEST SUITE
████████████████████████████████████████████████████████████

────────────────────────────────────────────────────────────
NORMAL TEST CASES (3)
────────────────────────────────────────────────────────────
✓ Test Case 1: Both True
✓ Test Case 2: Both False
✓ Test Case 3: Mixed Values

────────────────────────────────────────────────────────────
EDGE TEST CASES (3)
────────────────────────────────────────────────────────────
✓ Test Case 4: Integer Inputs
✓ Test Case 5: Implication Verification
✓ Test Case 6: Biconditional Verification

============================================================
TEST SUMMARY
============================================================
Total Tests: 6
  - Normal Cases: 3 ✓
  - Edge Cases: 3 ✓

✅ ALL TESTS PASSED ✅
============================================================
```

## Author

Created for Discrete Mathematics course assignment.