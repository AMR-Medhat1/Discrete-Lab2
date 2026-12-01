"""
Sanity tests for Lab 2 (Number Theory).

How to use:
  1. Put this file in the same folder as your lab2_<ID1>_<ID2>.py
  2. Run it:      python test_lab2.py
     (or pick a file yourself:  python test_lab2.py lab2_24010313_24010425.py)

Each test prints one character:  .  passed    F  wrong answer    E  your code crashed
At the end you get a summary: "OK", or "FAILED" with the details of each problem.

These tests only use simple cases from the handout's definitions. Passing them is a good sign,
not a guarantee: your code is graded with more cases, so add your own tests too.
"""
import builtins
import glob
import importlib.util
import os
import re
import sys
import unittest


# ----------------------------------------------------------------------
# Load your lab file (you do not need to read or change this part)
# ----------------------------------------------------------------------
def find_lab_file():
    if len(sys.argv) > 1 and sys.argv[1].endswith(".py"):
        return sys.argv.pop(1)
    folder = os.path.dirname(os.path.abspath(__file__))
    files = [f for f in glob.glob(os.path.join(folder, "lab2_*.py"))
             if os.path.basename(f) != "lab2_template.py"]
    if len(files) == 1:
        return files[0]
    if not files:
        sys.exit("No lab2_<ID1>_<ID2>.py found next to test_lab2.py. "
                 "Rename your copy of the template, or run:  python test_lab2.py yourfile.py")
    sys.exit("More than one lab2_*.py found. Choose one:  python test_lab2.py yourfile.py")


def load(path):
    def no_input(*args):
        raise RuntimeError("input() was called while loading your file. Move it inside main().")

    real_input = builtins.input
    builtins.input = no_input
    try:
        spec = importlib.util.spec_from_file_location("student_lab2", path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    finally:
        builtins.input = real_input
    return module


LAB_FILE = find_lab_file()
try:
    lab = load(LAB_FILE)
except RuntimeError as error:
    sys.exit(str(error))


# ----------------------------------------------------------------------
# 1. Prime Number Checker
# ----------------------------------------------------------------------
class TestSieve(unittest.TestCase):

    def test_primes_up_to_30(self):
        self.assertEqual(list(lab.sieve(30)), [2, 3, 5, 7, 11, 13, 17, 19, 23, 29])

    def test_limit_is_included_when_prime(self):
        self.assertEqual(list(lab.sieve(13)), [2, 3, 5, 7, 11, 13])

    def test_no_primes_below_2(self):
        self.assertEqual(list(lab.sieve(1)), [])


class TestIsPrime(unittest.TestCase):

    def test_primes(self):
        for n in (2, 3, 5, 13, 97):
            with self.subTest(n=n):
                self.assertIs(lab.is_prime(n), True)

    def test_not_primes(self):
        for n in (1, 4, 9, 15, 100):
            with self.subTest(n=n):
                self.assertIs(lab.is_prime(n), False)


# ----------------------------------------------------------------------
# 2. Prime Factorization
# ----------------------------------------------------------------------
class TestPrimeFactors(unittest.TestCase):

    def test_handout_example(self):
        self.assertEqual(list(lab.prime_factors(360)), [2, 2, 2, 3, 3, 5])

    def test_a_prime_is_its_own_factor(self):
        self.assertEqual(list(lab.prime_factors(13)), [13])


# ----------------------------------------------------------------------
# 3. GCD and LCM
# ----------------------------------------------------------------------
class TestGcdLcm(unittest.TestCase):

    def test_gcd_euclid(self):
        self.assertEqual(lab.gcd_euclid(48, 18), 6)

    def test_lcm_euclid(self):
        self.assertEqual(lab.lcm_euclid(4, 6), 12)

    def test_lcm_is_a_whole_number(self):
        self.assertIsInstance(lab.lcm_euclid(4, 6), int, "use // so the LCM stays an int (12, not 12.0)")

    def test_gcd_factorization(self):
        self.assertEqual(lab.gcd_factorization(48, 18), 6)

    def test_lcm_factorization(self):
        self.assertEqual(lab.lcm_factorization(4, 6), 12)

    def test_both_methods_agree(self):
        # a) and b) are two ways to compute the same numbers, so they must give the same answers
        for a, b in [(12, 18), (360, 84), (7, 13), (20, 20)]:
            with self.subTest(a=a, b=b):
                self.assertEqual(lab.gcd_factorization(a, b), lab.gcd_euclid(a, b))
                self.assertEqual(lab.lcm_factorization(a, b), lab.lcm_euclid(a, b))


if __name__ == "__main__":
    print(f"Testing {os.path.basename(LAB_FILE)}\n", file=sys.stderr, flush=True)
    unittest.main(verbosity=1)