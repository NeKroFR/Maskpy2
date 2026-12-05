# Maskpy²

Maskpy² is a python obfuscator combining source-level transformations, encrypted bytecode, and nested virtual machines with a custom ISA.

## Features

**Nested polymorphic virtual machines:**
Functions can be lifted to a custom ISA executed by a generated interpreter. A configurable number of VMs (3–5 by default, tunable via `-v`) are stacked per function, and the IR is split across them so no single interpreter sees the whole function. Each VM is independently randomized:

- Architecture: pure stack, register-based (8 regs), or hybrid.
- Shuffled opcode table (opcode bytes differ per VM).
- Per-VM compound/fused opcodes (e.g. `LOAD_ADD`, `PUSH_STORE`, `LOAD2`).
- Random `NOP` padding in the bytecode stream.

**Withheld opcodes & self-modifying dispatch:**
Some opcode handlers are left out of the static interpreter and patched into the dispatch table at runtime. The VM can't run the program until it has finished patching itself, which breaks naive static lifting and makes the dispatch table hard to fingerprint.

**Cross-VM data flow:**
Nested VMs talk to each other through shared stacks and explicit `VM_YIELD` instructions. Control and data flow only make sense if you reason about all the VMs at once.

**Layered VM crypto:**
xoshiro256** drives the keystream, XTEA encrypts bytecode segments, and SipHash handles key derivation and integrity tags. Each VM has its own derived key.

**Polymorphic bytecode encryption (JIT-decrypted):**
Functions that aren't lifted to the VM are compiled to CPython bytecode, stripped of metadata (`co_filename`, `co_name`, `co_qualname`), and padded with dead instructions (`NOP`, `LOAD_CONST`/`POP_TOP` pairs). The result is encrypted using one of three randomly chosen compositions of a PCG64 XOR stream and a PCG-driven byte permutation, then authenticated with HMAC-SHA256. The cleartext code object only exists after the first call, rebuilt by a trampoline.

**Mixed boolean-arithmetic (MBA):**
Arithmetic and boolean integer expressions are rewritten into equivalent but messier MBA forms over two passes. A growth budget stops the rewriting from exploding on large expressions, and float-producing operations are left untouched.

**Constant unfolding:**
Numeric and boolean constants are expanded into expression trees that evaluate to the original value, so the constant isn't visible anymore.

**String & bytes encryption:**
String and bytes literals at module and function level are XOR-encrypted at compile time with a per-literal random key and decrypted on demand by a small runtime helper. f-strings and empty strings are left alone to avoid breaking formatted expressions.

**Anti-debug guards:**
Both the VM entry and each JIT trampoline check `sys.gettrace()` / `sys.getprofile()` and raise a decoy exception when a tracer or profiler is attached.

**Comment, docstring & identifier stripping:**
Comments and docstrings are dropped. Local variables, closures and class-body locals are renamed to opaque tokens (`X1`, `X2`, …). Function parameters and module-level names are preserved so keyword calls, public APIs, module state and cross-module imports keep working.

## Limitations

Maskpy² is obfuscation, not encryption against a determined attacker who can run and instrument Python. Key material, opcode tables and integrity tags must exist in the output for the program to run; a patient analyst can recover them. The protections are designed to raise cost and catch casual tampering, not to make recovery impossible.

- Output produced by the JIT path is specific to the CPython minor version used at build time (`marshal` format).
- Functions the VM cannot represent (comprehensions, generators, `with`, `raise`, `assert`, `match`, imports inside a function, f-string format specs, closures, introspection/frame access, …) fall back to the JIT path; the VM never emits partial or silently wrong IR.
- Async functions use the JIT path. Module-level code is string-encrypted; only top-level functions are lifted to the VM/JIT.
- Module-level names are preserved, and modules that use dynamic name introspection (`locals`, `globals`, `eval`, `exec`, dynamic `getattr`, `import *`) run with identifier renaming disabled to preserve semantics.
- Generated VM modules raise `sys.setrecursionlimit` to at least 4000 to compensate for the VM's extra interpreter frames; this is a process-wide setting.
- Parameter and attribute names are intentionally preserved so keyword calls and public APIs keep working.

## Installation & Usage

```sh
git clone git@github.com:NeKroFR/Maskpy2.git
cd Maskpy2/
python Maskpy2.py <input.py> [-o output.py] [-f func1 func2 ...] [-v N] [--seed S]
```

- `-o, --output`: output file (default: `<input>_obfuscated.py`)
- `-f, --functions`: functions to obfuscate (default: all top-level functions)
- `-v, --vm-count`: VMs per function (default: random 3–5; `-v 1` forces one)
- `--seed`: seed for reproducible output

You can find some samples under `tests/` and `ctf/` (flag format: `flag{...}`).
