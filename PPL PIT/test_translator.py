"""
Test script for the Pseudo-code to Python Translator.
Runs all test cases and verifies the output.
"""

from main import translate_pseudocode
from error_handler import PseudoCodeSyntaxError


def test_case(name: str, input_file: str, expected_output: str = None, expect_error: bool = False):
    """Run a single test case."""
    print(f"\n{'='*60}")
    print(f"Test: {name}")
    print(f"{'='*60}")
    
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            pseudocode = f.read()
        
        print("\nInput (Pseudo-code):")
        print(pseudocode)
        print("\n" + "-"*60)
        
        try:
            python_code = translate_pseudocode(pseudocode)
            print("\nOutput (Python code):")
            print(python_code)
            
            if expect_error:
                print("\n❌ FAILED: Expected error but got successful translation")
                return False
            elif expected_output:
                # Normalize whitespace for comparison
                normalized_output = '\n'.join(line.rstrip() for line in python_code.split('\n') if line.strip())
                normalized_expected = '\n'.join(line.rstrip() for line in expected_output.split('\n') if line.strip())
                
                if normalized_output == normalized_expected:
                    print("\n✅ PASSED: Output matches expected")
                    return True
                else:
                    print("\n❌ FAILED: Output does not match expected")
                    print("\nExpected:")
                    print(expected_output)
                    return False
            else:
                print("\n✅ PASSED: Translation successful (no expected output provided)")
                return True
                
        except PseudoCodeSyntaxError as e:
            if expect_error:
                print(f"\n✅ PASSED: Got expected error: {e}")
                return True
            else:
                print(f"\n❌ FAILED: Unexpected error: {e}")
                return False
                
    except FileNotFoundError:
        print(f"❌ FAILED: Test file '{input_file}' not found")
        return False
    except Exception as e:
        print(f"❌ FAILED: Unexpected exception: {e}")
        return False


def main():
    """Run all test cases."""
    print("Pseudo-code to Python Translator - Test Suite")
    print("=" * 60)
    
    results = []
    
    # Test 1: Basic assignment and arithmetic
    results.append(test_case(
        "Test 1: Basic Assignment and Arithmetic",
        "test1.txt",
        expected_output="a = 3\nb = 6\nsum = a + b\nprint(sum)"
    ))
    
    # Test 2: FOR loop
    results.append(test_case(
        "Test 2: FOR Loop",
        "test2.txt",
        expected_output="n = 5\nfor i in range(1, n + 1):\n    print(i)"
    ))
    
    # Test 3: Error case - missing ENDIF
    results.append(test_case(
        "Test 3: Error - Missing ENDIF",
        "test3.txt",
        expect_error=True
    ))
    
    # Test 4: IF-ELSE statement
    results.append(test_case(
        "Test 4: IF-ELSE Statement",
        "test4.txt",
        expected_output="x = 10\nif x < 5:\n    print(\"small\")\nelse:\n    print(\"big\")"
    ))
    
    # Test 5: IF-ELSE with comparison
    results.append(test_case(
        "Test 5: IF-ELSE with Comparison",
        "test5.txt",
        expected_output="x = 3\ny = 7\nif x < y:\n    print(\"smaller\")\nelse:\n    print(\"bigger\")"
    ))
    
    # Summary
    print("\n" + "="*60)
    print("Test Summary")
    print("="*60)
    passed = sum(results)
    total = len(results)
    print(f"Passed: {passed}/{total}")
    print(f"Failed: {total - passed}/{total}")
    
    if passed == total:
        print("\n🎉 All tests passed!")
        return 0
    else:
        print("\n⚠️  Some tests failed.")
        return 1


if __name__ == "__main__":
    exit(main())

