"""
Quick test to verify the translator works correctly.
"""

from main import translate_pseudocode

# Test 1: Basic assignment
print("=" * 60)
print("Test 1: Basic Assignment")
print("=" * 60)
test1 = """START
SET a TO 3
SET b TO 6
SET sum TO a + b
DISPLAY sum
END"""
result1 = translate_pseudocode(test1)
print("Input:")
print(test1)
print("\nOutput:")
print(result1)
print("\nExpected:")
print("a = 3\nb = 6\nsum = a + b\nprint(sum)")
print()

# Test 2: FOR loop
print("=" * 60)
print("Test 2: FOR Loop")
print("=" * 60)
test2 = """START
SET n TO 5
FOR i FROM 1 TO n DO
    DISPLAY i
ENDFOR
END"""
result2 = translate_pseudocode(test2)
print("Input:")
print(test2)
print("\nOutput:")
print(result2)
print("\nExpected:")
print("n = 5\nfor i in range(1, n + 1):\n    print(i)")
print()

# Test 3: Error case
print("=" * 60)
print("Test 3: Error Case (Missing ENDIF)")
print("=" * 60)
test3 = """START
SET x TO 10
IF x < 5 THEN
    DISPLAY "small"
END"""
try:
    result3 = translate_pseudocode(test3)
    print("ERROR: Should have raised an exception!")
except Exception as e:
    print(f"Caught error (as expected): {e}")
print()

print("=" * 60)
print("All quick tests completed!")
print("=" * 60)

