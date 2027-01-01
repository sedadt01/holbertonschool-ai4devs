# Fix Validation

Manual tweaks beyond AI suggestions: none.
Test commands are run from inside `bug_fixes/`.

## Bug 1 – bug1_fixed.py
- **Input**: [1,2,3,4,5], n=3
- **Expected Output**: [3,4,5]
- **Before Fix**: [2,3,4,5] ❌ (one item too many)
- **Actual Output**: [3,4,5] ✅
- **Confirmation**: ✔ Fix works.

**Test log**:
```
$ python3 -B -c "from bug1_fixed import last_n_items; print(last_n_items([1,2,3,4,5], 3))"
[3, 4, 5]
```

## Bug 2 – bug2_fixed.js
- **Input**: "Debugging Assistant"
- **Expected Output**: 6
- **Before Fix**: SyntaxError: Unexpected token '{' ❌ (script does not run)
- **Actual Output**: 6 ✅
- **Confirmation**: ✔ Fix works.

**Test log**:
```
$ node bug2_fixed.js
6
```

## Bug 3 – bug3_fixed.py
- **Input**: {"Aysel": [90,85,77], "Murad": [], "Lala": [68,94]}
- **Expected Output**: Aysel: 84.0, Murad: N/A, Lala: 81.0
- **Before Fix**: Aysel: 84.0, then ZeroDivisionError ❌
- **Actual Output**: Aysel: 84.0, Murad: N/A, Lala: 81.0 ✅
- **Confirmation**: ✔ Fix works.

**Test log**:
```
$ python3 bug3_fixed.py
Aysel: 84.0
Murad: N/A
Lala: 81.0
```

## Bug 4 – bug4_fixed.js
- **Input**: 1 × "4.50", 4 × "1.25", 1 × "20.00"
- **Expected Output**: 29.5
- **Before Fix**: 04.50520.00 ❌ (prices joined as text)
- **Actual Output**: 29.5 ✅
- **Confirmation**: ✔ Fix works.

**Test log**:
```
$ node bug4_fixed.js
Total: 29.5
```

## Bug 5 – bug5_fixed.c
- **Input**: [-12,-5,-30,-8]
- **Expected Output**: -5
- **Before Fix**: 0 ❌
- **Actual Output**: -5 ✅
- **Confirmation**: ✔ Fix works.

**Test log**:
```
$ gcc -Wall bug5_fixed.c -o /tmp/bug5 && /tmp/bug5
Warmest: -5
```
