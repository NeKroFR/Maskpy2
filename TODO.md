# TODO

## Anti-tampering (remaining)

- [ ] Bind MORPH masks/targets to the runtime integrity value so static patching is insufficient
- [ ] Verify bytecode, opcode table, handler table and interpreter `__code__` as one chained check
- [ ] Add mutation tests: flip bytes in ciphertext/opcode table/integrity tag and require failure
- [ ] Avoid keeping the decrypted JIT code object resident after the first call
- [ ] Consider HMAC-SHA256 instead of 64-bit SipHash for VM segments
- [ ] Detect `sys.monitoring` and other Python 3.12+ tracing hooks

## Known limitations

- Pure-Python obfuscation cannot hide keys from an attacker who can run the output
- `marshal` output is CPython-minor-version specific
- Async functions, generators, comprehensions and f-string format specs use the JIT path
- Module-level names are preserved for import/state compatibility; dynamic introspection (`locals`, `globals`, `eval`, dynamic `getattr`, `import *`) disables identifier renaming
- VM modules raise the process-wide `sys.setrecursionlimit` to at least 4000 to offset interpreter frames
- Committed `*_obfuscated.py` samples are generated artifacts and can be regenerated
