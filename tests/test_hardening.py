"""Deterministic anti-tampering tests for the VM hardening sprint.

These call the generators directly (no CLI/subprocess) so every mutation is
fast and reproducible. Mutations replace source spans, leaving the rest of
the generated file byte-identical.
"""

import ast
import os
import random
import re
import sys
import types
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))

from vm_obf import vm_obfuscate_function, _apply_morph_corruption
from vm_crypto import vm_integrity, derive_bind_byte, chain_tag
from bytecode_obf import encrypt_function

DECOYS = (MemoryError, RecursionError, RuntimeError, OSError)

FIXTURE = '''def target(a: int, b: int) -> int:
    c = a + b
    d = c * 3
    e = d - a
    f = e + b
    return f
'''

EXPECTED = 20


def generate(seed=1, vm_count=1):
    random.seed(seed)
    source = vm_obfuscate_function(FIXTURE, 'target', vm_count=vm_count)
    if source is None:
        raise AssertionError('VM generator declined the fixture (silent JIT fallback)')
    return source


def run_target(source):
    ns = {}
    exec(compile(source, '<generated>', 'exec'), ns)
    return ns['target'](2, 4)


def replace_list_literal(source, name, mutate):
    match = re.search(rf'(?m)^(    {re.escape(name)} = )(\[.*\])$', source)
    if match is None:
        raise AssertionError(f'{name} list not found in generated source')
    values = mutate(ast.literal_eval(match.group(2)))
    return source[:match.start(2)] + repr(values) + source[match.end(2):]


def replace_morph_sites(source, mutate):
    match = re.search(r'(?m)^(    for _mp in )(\[.*?\])(:)$', source)
    if match is None:
        raise AssertionError('MORPH site list not found in generated source')
    sites = mutate(ast.literal_eval(match.group(2)))
    return source[:match.start(2)] + repr(sites) + source[match.end(2):]


def flip_first_list_int(source, name, transform):
    match = re.search(rf'(?m)^    {name} = \[(-?\d+)', source)
    if match is None:
        raise AssertionError(f'{name} not found in generated source')
    old = int(match.group(1))
    return source[:match.start(1)] + str(transform(old)) + source[match.end(1):]


def flip_list_int_at(source, name, index):
    def mutate(values):
        values = list(values)
        values[index] ^= 1
        return values
    return replace_list_literal(source, name, mutate)


def flip_bytes_literal_after(source, marker):
    start = source.index(marker) + len(marker)
    while source[start] == ' ':
        start += 1
    if source[start] != 'b':
        raise AssertionError(f'no bytes literal after {marker!r}')
    quote = source[start + 1]
    end = start + 2
    while True:
        if source[end] == '\\':
            end += 2
            continue
        if source[end] == quote:
            break
        end += 1
    value = ast.literal_eval(source[start:end + 1])
    mutated = bytes([value[0] ^ 1]) + value[1:]
    return source[:start] + repr(mutated) + source[end + 1:]


def flip_handler_blob(source):
    match = re.search(r'(?m)^(    _hs0 = bytes\(b \^ .*?enumerate\(\[)(-?\d+)', source)
    if match is None:
        raise AssertionError('encrypted handler blob not found')
    old = int(match.group(2))
    return source[:match.start(2)] + str(old ^ 1) + source[match.end(2):]


def morph_sites(source):
    match = re.search(r'(?m)^    for _mp in (\[.*?\]):$', source)
    if match is None:
        raise AssertionError('MORPH site list not found')
    return ast.literal_eval(match.group(1))


class VMFixture(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = generate(seed=1, vm_count=1)
        if 'compare_digest(_iv0, ' not in cls.source:
            raise AssertionError('VM fixture has no HMAC tag')
        if 'compare_digest(_h.digest(), ' not in cls.source:
            raise AssertionError('VM fixture has no chained tag')
        if '_hs0 = bytes(b ^ ' not in cls.source:
            raise AssertionError('VM fixture has no withheld handler blob')
        if '_mb0 = ((_iv0[0] % 255) + 1)' not in cls.source:
            raise AssertionError('VM fixture does not derive MORPH key from integrity')
        if not morph_sites(cls.source):
            raise AssertionError('VM fixture has no MORPH site')

    def assert_decoy(self, source):
        with self.assertRaises(DECOYS):
            run_target(source)

    # --- item 1: mutation tests -------------------------------------------

    def test_untampered_returns_expected(self):
        self.assertEqual(run_target(self.source), EXPECTED)

    def test_ciphertext_byte_flip_fails(self):
        mutated = flip_first_list_int(self.source, '_ed0', lambda v: v ^ 1)
        self.assertNotEqual(mutated, self.source)
        self.assert_decoy(mutated)

    def test_opcode_table_flip_fails(self):
        mutated = flip_first_list_int(self.source, '_ot0', lambda v: (v + 1) % 256)
        self.assertNotEqual(mutated, self.source)
        self.assert_decoy(mutated)

    def test_integrity_tag_flip_fails(self):
        mutated = flip_bytes_literal_after(self.source, 'compare_digest(_iv0, ')
        self.assertNotEqual(mutated, self.source)
        self.assert_decoy(mutated)

    def test_handler_blob_flip_fails(self):
        mutated = flip_handler_blob(self.source)
        self.assertNotEqual(mutated, self.source)
        # The chained check runs before exec(), so a corrupt handler blob
        # must surface as a decoy, never as a SyntaxError from exec().
        self.assert_decoy(mutated)

    def test_handler_key_flip_fails(self):
        mutated = flip_bytes_literal_after(self.source, '_hs0 = bytes(b ^ ')
        self.assertNotEqual(mutated, self.source)
        self.assert_decoy(mutated)

    def test_unmutated_multi_vm_runs(self):
        self.assertEqual(run_target(generate(seed=2, vm_count=3)), EXPECTED)

    # --- item 2: HMAC-SHA256 segment integrity -----------------------------

    def test_vm_integrity_is_hmac_sha256(self):
        key = bytes(range(32))
        tag = vm_integrity(key, 0, b'x')
        self.assertEqual(len(tag), 32)
        self.assertNotEqual(tag, vm_integrity(key, 0, b'y'))
        self.assertNotEqual(tag, vm_integrity(key, 1, b'x'))

    def test_generated_uses_compare_digest_no_siphash(self):
        self.assertIn('compare_digest', self.source)
        self.assertNotIn('def _sh', self.source)

    def test_chain_seed_bound_to_integrity_word(self):
        words = [1, 2, 3, 4]
        d1 = vm_integrity(b'k' * 32, 0, b'a')
        d2 = vm_integrity(b'k' * 32, 0, b'b')
        b1 = [w ^ int.from_bytes(d1[:8], 'little') for w in words]
        b2 = [w ^ int.from_bytes(d2[:8], 'little') for w in words]
        self.assertNotEqual(b1, b2)
        self.assertEqual([w ^ int.from_bytes(d1[:8], 'little') for w in b1], words)

    # --- item 3: tracing / monitoring hooks -------------------------------

    def test_gettrace_detected(self):
        with mock.patch.object(sys, 'gettrace', lambda: object()):
            self.assert_decoy(self.source)

    def test_getprofile_detected(self):
        with mock.patch.object(sys, 'getprofile', lambda: object()):
            self.assert_decoy(self.source)

    def test_sys_monitoring_detected(self):
        fake = types.SimpleNamespace(get_tool=lambda tool: 'probe' if tool == 0 else None)
        with mock.patch.object(sys, 'monitoring', fake):
            self.assert_decoy(self.source)

    def test_no_trace_hooks_runs(self):
        self.assertEqual(run_target(self.source), EXPECTED)

    def test_jit_trampoline_monitoring(self):
        random.seed(11)
        jit = encrypt_function('def jtarget(x: int) -> int:\n    return x + 1\n', 'jtarget')
        self.assertIn('jtarget = ', jit)
        ns = {}
        exec(compile(jit, '<jit>', 'exec'), ns)
        fake = types.SimpleNamespace(get_tool=lambda tool: 'probe')
        with mock.patch.object(sys, 'monitoring', fake):
            with self.assertRaises(DECOYS):
                ns['jtarget'](1)

    # --- item 4: chained integrity ----------------------------------------

    def test_interpreter_code_patch_fails(self):
        mutated, count = re.subn(
            r'(?m)^(def _vm\d+\([^\n]*\):\n)',
            r'\1    _chain_probe = 0\n', self.source, count=1)
        self.assertEqual(count, 1)
        self.assertNotEqual(mutated, self.source)
        self.assert_decoy(mutated)

    def test_chain_tag_flip_fails(self):
        mutated = flip_bytes_literal_after(self.source, 'compare_digest(_h.digest(), ')
        self.assertNotEqual(mutated, self.source)
        self.assert_decoy(mutated)

    def test_generator_returns_vm(self):
        self.assertIsNotNone(generate(seed=1, vm_count=1))

    def test_chain_tag_framing(self):
        entries = [{'integrity': b'a' * 32, 'bytecode': b'bc', 'opcode_table': b'\x01',
                    'handler': b'', 'handler_meta': b'[]', 'morph_key': 3}]
        base = chain_tag(b'k' * 32, entries, b'[1]', b"['n']", b'\x00\x01')
        self.assertEqual(base, chain_tag(b'k' * 32, entries, b'[1]', b"['n']", b'\x00\x01'))
        self.assertNotEqual(base, chain_tag(b'k' * 32, entries, b'[2]', b"['n']", b'\x00\x01'))
        changed = [dict(entries[0], morph_key=4)]
        self.assertNotEqual(base, chain_tag(b'k' * 32, changed, b'[1]', b"['n']", b'\x00\x01'))

    # --- item 5: MORPH mask binding ---------------------------------------

    def test_morph_mask_binding_roundtrip(self):
        op_map = {'MORPH': 0xAA, 'ADD': 0x20}
        # MORPH at 0 (target=4, raw mask=0x11), ADD opcode at 4
        bytecode = bytes([0xAA, 4, 0, 0x11, 0x20])
        ir = [('MORPH', 4, 0x11), ('ADD',)]
        out = _apply_morph_corruption(bytecode, ir, op_map, {'ADD'},
                                      set(), set(), set(), mask_key=0x33)
        self.assertEqual(out[3], 0x11 ^ 0x33)
        self.assertEqual(out[4], 0x20 ^ 0x11)
        recovered_raw = out[3] ^ 0x33
        self.assertEqual(out[4] ^ recovered_raw, 0x20)

    def test_morph_bind_depends_on_integrity(self):
        d1 = bytes([10]) + bytes(31)
        d2 = bytes([20]) + bytes(31)
        bind1 = derive_bind_byte(d1)
        bind2 = derive_bind_byte(d2)
        key = 0x42
        stored = key ^ bind1
        self.assertEqual(stored ^ bind1, key)
        self.assertNotEqual(stored ^ bind2, key)

    def test_generated_morph_uses_bind(self):
        self.assertIn('_mb0 = ((_iv0[0] % 255) + 1)', self.source)
        self.assertNotIn('morph_blob', self.source)
        self.assertRegex(self.source, r'\^ _mb0')

    def test_runtime_morph_key_patch_fails(self):
        match = re.search(r'(?m)^(    _mb0 = ).*$', self.source)
        mutated = self.source[:match.start()] + match.group(1) + '44' + self.source[match.end():]
        self.assertNotEqual(mutated, self.source)
        self.assert_decoy(mutated)

    def test_morph_mask_ciphertext_flip_fails(self):
        mask_pos = morph_sites(self.source)[0][0]
        mutated = flip_list_int_at(self.source, '_ed0', mask_pos)
        self.assertNotEqual(mutated, self.source)
        self.assert_decoy(mutated)

    def test_morph_target_ciphertext_flip_fails(self):
        target_pos = morph_sites(self.source)[0][1]
        mutated = flip_list_int_at(self.source, '_ed0', target_pos)
        self.assertNotEqual(mutated, self.source)
        self.assert_decoy(mutated)

    def test_morph_site_metadata_flip_fails(self):
        def mutate(sites):
            mask_pos, target = sites[0]
            return [(mask_pos, target ^ 0xFF)] + sites[1:]
        mutated = replace_morph_sites(self.source, mutate)
        self.assertNotEqual(mutated, self.source)
        self.assert_decoy(mutated)

    def test_morph_function_runs(self):
        self.assertEqual(run_target(self.source), EXPECTED)


class GeneratedSamples(unittest.TestCase):
    def test_refreshed_samples_have_hardening_markers(self):
        # tests/test_edge_obfuscated.py is a pre-existing modified artifact and
        # is intentionally left alone; only these three were regenerated.
        for rel in ('tests/test1_obfuscated.py', 'tests/test2_obfuscated.py',
                    'ctf/challenge_obfuscated.py'):
            path = os.path.join(ROOT, rel)
            with open(path, encoding='utf-8') as f:
                text = f.read()
            with self.subTest(path=rel):
                self.assertIn('MASKPY-CHAIN', text)
                self.assertIn('_mb0', text)
                self.assertNotIn('def _sh', text)


class DispatchConstants(unittest.TestCase):
    """F2: code-object constants must be covered, not just co_code."""

    @classmethod
    def setUpClass(cls):
        cls.sources = {v: generate(seed=2, vm_count=v) for v in range(1, 6)}

    def assert_decoy(self, source):
        with self.assertRaises(DECOYS):
            run_target(source)

    def test_segs_truncation_fails(self):
        for v, source in self.sources.items():
            match = re.search(r'(?m)^(    _segs = )(\[.*\])$', source)
            self.assertIsNotNone(match, v)
            segs = ast.literal_eval(match.group(2))
            shortened = segs[:-1] if len(segs) > 1 else []
            mutated = source[:match.start(2)] + repr(shortened) + source[match.end(2):]
            self.assertNotEqual(mutated, source, v)
            with self.subTest(vm_count=v):
                self.assert_decoy(mutated)

    def test_segs_reorder_fails(self):
        for v in range(2, 6):
            source = self.sources[v]
            match = re.search(r'(?m)^(    _segs = )(\[.*\])$', source)
            segs = ast.literal_eval(match.group(2))
            reordered = list(reversed(segs))
            if reordered == segs:
                reordered = segs[1:] + segs[:1]
            if reordered == segs:
                continue
            mutated = source[:match.start(2)] + repr(reordered) + source[match.end(2):]
            with self.subTest(vm_count=v):
                self.assert_decoy(mutated)

    def test_vm_scalar_constant_edit_fails(self):
        mutated = self.sources[1].replace('_regs0 = [None] * 8',
                                          '_regs0 = [None] * 9', 1)
        self.assertNotEqual(mutated, self.sources[1])
        self.assert_decoy(mutated)


if __name__ == '__main__':
    unittest.main()
