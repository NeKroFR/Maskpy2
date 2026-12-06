# TODO

## Anti-tampering (remaining)

- [x] Derive the MORPH mask key directly from the verified integrity digest (no standalone literal); masks and targets stay structural but chain-covered
- [x] Verify bytecode, opcode table, handler source/metadata, consts/names, and a stable serialization of interpreter code/constants/names/locals as one chained HMAC-SHA256 check in `_init`
- [x] Add mutation tests: flip ciphertext/opcode table/integrity tag/handler blob/MORPH key/masks/dispatch constants/interpreter code and require a decoy
- [ ] Avoid keeping the decrypted JIT code object resident after the first call
- [x] Use HMAC-SHA256 instead of 64-bit SipHash for VM segment integrity (SipHash remains build-time KDF only)
- [x] Detect `sys.monitoring` and other Python 3.12+ tracing hooks in VM `_init`/`_vm` and the JIT trampoline

## Known limitations

- Pure-Python obfuscation cannot hide keys from an attacker who can run the output
- `marshal` and VM output are CPython-minor-version specific (the VM chain pins a serialization of `_vm.__code__` including its constants/names/locals)
- `_init` and its code-object serializer helper are the root of trust: their bytecode, the embedded keys/tag and the module wrapper are not verified; a file-write attacker can recompute all embedded tags
- `sys.monitoring` detection cannot catch an in-process patch of `sys.monitoring` itself or an out-of-process debugger
- Async functions, generators, comprehensions and f-string format specs use the JIT path
- Module-level names are preserved for import/state compatibility; dynamic introspection (`locals`, `globals`, `eval`, dynamic `getattr`, `import *`) disables identifier renaming
- VM modules raise the process-wide `sys.setrecursionlimit` to at least 4000 to offset interpreter frames
- Committed `*_obfuscated.py` samples are generated artifacts and can be regenerated; `tests/test1_obfuscated.py`, `tests/test2_obfuscated.py` and `ctf/challenge_obfuscated.py` were refreshed with the hardened generator, while the pre-existing `tests/test_edge_obfuscated.py` was intentionally left untouched
