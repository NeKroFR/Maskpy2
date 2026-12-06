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
xoshiro256** drives the keystream, XTEA encrypts bytecode segments, and SipHash is used only as a build-time key-derivation function. Each VM has its own derived XTEA key and an HMAC-SHA256 tag over its encrypted segment; the runtime keystream seed is XOR-bound to that tag.

**VM integrity chain:**
On the first call, `_init` recomputes one HMAC-SHA256 chain over each VM's decrypted bytecode, runtime opcode table, decrypted handler source and handler metadata, segment digest and MORPH mask key, followed by the constants/names tables and a stable serialization of the interpreter code object (`co_code`, `co_consts`, `co_names`, `co_varnames`, free/cell vars and the exception table). The expected tag is embedded in `_init`, compared in constant time, and checked before any handler source is executed. Patching the VM bytecode, opcode table, handler blob, integrity tag, dispatch constants or interpreter code raises a decoy exception instead of silently returning a value.

**MORPH binding:**
The segment tag is computed over the raw bytecode with the MORPH mask/target bytes zeroed, so the runtime mask key can be derived directly from the verified integrity digest without a fixed-point equation. That derived key is itself included in the chained tag and is used both to encode the masks at build time and to recover them at runtime; there is no separate pattable binding literal. Target offsets stay structural (they are baked into `u16` operands) but the whole bytecode, including masks and targets, is covered by the chained integrity check.

**Polymorphic bytecode encryption (JIT-decrypted):**
Functions that aren't lifted to the VM are compiled to CPython bytecode, stripped of metadata (`co_filename`, `co_name`, `co_qualname`), and padded with dead instructions (`NOP`, `LOAD_CONST`/`POP_TOP` pairs). The result is encrypted using one of three randomly chosen compositions of a PCG64 XOR stream and a PCG-driven byte permutation, then authenticated with HMAC-SHA256. The cleartext code object only exists after the first call, rebuilt by a trampoline.

**Mixed boolean-arithmetic (MBA):**
Arithmetic and boolean integer expressions are rewritten into equivalent but messier MBA forms over two passes. A growth budget stops the rewriting from exploding on large expressions, and float-producing operations are left untouched.

**Constant unfolding:**
Numeric and boolean constants are expanded into expression trees that evaluate to the original value, so the constant isn't visible anymore.

**String & bytes encryption:**
String and bytes literals at module and function level are XOR-encrypted at compile time with a per-literal random key and decrypted on demand by a small runtime helper. f-strings and empty strings are left alone to avoid breaking formatted expressions.

**Anti-debug guards:**
The VM `_init` and per-call `_vm` entry, and each JIT trampoline on its first call, check `sys.gettrace()` / `sys.getprofile()` and all six `sys.monitoring` tool slots; a tracer, profiler, coverage tool, optimizer or debugger registered through `sys.monitoring` raises a decoy exception.

**Comment, docstring & identifier stripping:**
Comments and docstrings are dropped. Local variables, closures and class-body locals are renamed to opaque tokens (`X1`, `X2`, …). Function parameters and module-level names are preserved so keyword calls, public APIs, module state and cross-module imports keep working.

## Limitations

Maskpy² is obfuscation, not encryption against a determined attacker who can run and instrument Python. Key material, opcode tables and integrity tags must exist in the output for the program to run; a patient analyst can recover them. The protections are designed to raise cost and catch casual tampering, not to make recovery impossible.

**What the VM integrity chain does not verify:** `_init` (together with its code-object serializer helper) is the root of trust. Its own bytecode, the embedded keys/tags and the module wrapper are not verified, and the first-call cache is trusted afterwards. Handler code objects created by `exec` are not re-checked, `_vm` line-number/name metadata is intentionally excluded, and CPython C-level hooks are out of scope. Unused XTEA padding beyond a segment's code length is not authenticated (it is never executed). An attacker who can write to the output file can recompute the HMACs, the derived MORPH key and the chain tag because all keys are embedded; the chain raises the cost of patching the interpreter, constants, tables or bytecode and catches casual/static tampering, but it is not a secret-key boundary.

- Output produced by the JIT path is specific to the CPython minor version used at build time (`marshal` format). VM output is also minor-version specific because the integrity chain pins a serialization of `_vm.__code__` (code plus constants/names/locals); generate and run VM output on the same CPython minor version.
- Functions the VM cannot represent (comprehensions, generators, `with`, `raise`, `assert`, `match`, imports inside a function, f-string format specs, closures, introspection/frame access, …) fall back to the JIT path; the VM never emits partial or silently wrong IR.
- Async functions use the JIT path. Module-level code is string-encrypted; only top-level functions are lifted to the VM/JIT.
- Module-level names are preserved, and modules that use dynamic name introspection (`locals`, `globals`, `eval`, `exec`, dynamic `getattr`, `import *`) run with identifier renaming disabled to preserve semantics.
- Generated VM modules raise `sys.setrecursionlimit` to at least 4000 to compensate for the VM's extra interpreter frames; this is a process-wide setting.
- The `sys.monitoring` guard cannot detect an in-process patch of `sys.monitoring` itself or an out-of-process debugger; it only observes registered tool slots. Running VM/JIT output under tools such as coverage intentionally trips the decoy.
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
