import os
import subprocess
import sys
import tempfile
import textwrap
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MASK = os.path.join(ROOT, 'Maskpy2.py')


class ObfuscatorRegression(unittest.TestCase):
    def check(self, source, seed=1):
        source = textwrap.dedent(source)
        with tempfile.TemporaryDirectory() as d:
            plain = os.path.join(d, 'case.py')
            obf = os.path.join(d, 'case_obf.py')
            with open(plain, 'w', encoding='utf-8') as f:
                f.write(source)
            expected = subprocess.run([sys.executable, plain], capture_output=True, text=True)
            self.assertEqual(expected.returncode, 0, expected.stderr)
            built = subprocess.run(
                [sys.executable, MASK, plain, '-o', obf, '--seed', str(seed)],
                capture_output=True, text=True)
            self.assertEqual(built.returncode, 0, built.stderr)
            actual = subprocess.run([sys.executable, obf], capture_output=True, text=True)
            self.assertEqual(actual.returncode, 0, actual.stderr)
            self.assertEqual(expected.stdout, actual.stdout)
            with open(obf, encoding='utf-8') as f:
                return source, f.read()

    def test_classes_future_imports(self):
        self.check('''
            from __future__ import annotations
            import os.path
            from os.path import *

            class C:
                def __init__(self, v):
                    self.v = v
                def double(self):
                    return self.v * 2

            class D(C):
                pass

            def target(x: int) -> str:
                return basename("/a/b") + str(D(x).double())

            print(target(3))
        ''')

    def test_argument_kinds_and_keywords(self):
        self.check('''
            def target(a: int, /, b: int = 2, *, c: int = 3):
                return a + b + c

            print(target(1))
            print(target(1, 5))
            print(target(1, c=10))
            print(target(1, b=4, c=5))
        ''')

    def test_decorator(self):
        self.check('''
            def deco(f):
                f.tagged = True
                def w(*a, **k):
                    return f(*a, **k) + 1
                return w

            @deco
            def target(x: int, *, y: int = 2) -> int:
                return x * y

            print(target(3), getattr(target, "tagged", False))
        ''')

    def test_match_and_chained(self):
        self.check('''
            def target(x: int):
                match x:
                    case 0:
                        return "zero"
                    case 1 | 2:
                        return "small"
                    case _:
                        return "big"

            def chain(a: int, b: int, c: int):
                return a < b < c

            print(target(0), target(2), target(9))
            print(chain(1, 2, 3), chain(1, 5, 3))
        ''')

    def test_iteration_none_and_loop_else(self):
        self.check('''
            def target(n: int):
                r = []
                for x in [1, None, 2]:
                    r.append(x)
                total = 0
                for i in range(n):
                    total += i
                else:
                    total += 1000
                return r, total

            print(target(4))
        ''')

    def test_nested_scope_shadowing(self):
        self.check('''
            x = 100

            def outer():
                def inner(x):
                    return x + 1
                return inner(5)

            print(outer(), x)
        ''')

    def test_module_level_strings_are_encrypted(self):
        source, output = self.check('''
            SECRET = "flag{module_secret}"

            def target():
                return SECRET

            print(target())
        ''')
        self.assertNotIn('flag{module_secret}', output)

    def test_mba_float_safety(self):
        self.check('''
            def target(a: int, b: int) -> float:
                return a / b + 1

            print(target(10, 4))
        ''')

    def test_many_locals_fallback(self):
        body = ''.join(f'    v{i} = {i}\n' for i in range(300))
        self.check('def target():\n' + body + '    return v0, v299\n\nprint(target())\n')

    def test_keyword_args_imports_and_except_tuple(self):
        self.check('''
            def helper(a, b=2):
                return a + b

            def target(x):
                import math
                try:
                    return int(x), math.floor(2.5), helper(1, b=4)
                except (ValueError, TypeError):
                    return "bad"

            print(target("5"))
            print(target("x"))
        ''')

    def test_async(self):
        self.check('''
            import asyncio

            async def target(x: int) -> int:
                await asyncio.sleep(0)
                return x + 1

            async def main():
                print(await target(2))

            asyncio.run(main())
        ''')

    def test_function_selection(self):
        _, output = self.check('''
            def chosen(a: int) -> int:
                return a + 1

            def untouched(a: int) -> int:
                return a * 2

            print(chosen(1), untouched(3))
        ''')
        self.assertIn('def ', output)


if __name__ == '__main__':
    unittest.main()
