# Fix Validation

Manual tweaks beyond AI suggestions: none.

## Bug 1 – bug1_fixed.py
- **Input**: [1,2,3,4,5], n=3
- **Expected Output**: [3,4,5]
- **Actual Output**: [3,4,5] ✅

- **Input**: [1,2,3,4,5], n=5
- **Expected Output**: [1,2,3,4,5]
- **Actual Output**: [1,2,3,4,5] ✅

## Bug 2 – bug2_fixed.js
- **Input**: "Debugging Assistant"
- **Expected Output**: 6
- **Actual Output**: 6 ✅

- **Input**: "rhythm"
- **Expected Output**: 0
- **Actual Output**: 0 ✅

## Bug 3 – bug3_fixed.py
- **Input**: {"Aysel": [90,85,77], "Murad": [], "Lala": [68,94]}
- **Expected Output**: Aysel: 84.0, Murad: N/A, Lala: 81.0
- **Actual Output**: Aysel: 84.0, Murad: N/A, Lala: 81.0 ✅

- **Input**: {"Solo": [0]}
- **Expected Output**: Solo: 0.0
- **Actual Output**: Solo: 0.0 ✅

## Bug 4 – bug4_fixed.js
- **Input**: sample cart (1 × "4.50", 4 × "1.25", 1 × "20.00")
- **Expected Output**: 29.5
- **Actual Output**: 29.5 ✅

- **Input**: empty cart []
- **Expected Output**: 0
- **Actual Output**: 0 ✅

## Bug 5 – bug5_fixed.c
- **Input**: [-12,-5,-30,-8]
- **Expected Output**: -5
- **Actual Output**: -5 ✅

- **Input**: [3,9,2]
- **Expected Output**: 9
- **Actual Output**: 9 ✅
