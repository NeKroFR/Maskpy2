import ast
import math
import random
import struct
import types

_BUILTIN_NAMES = (
    'list', 'bytes', 'bytearray', 'range', 'len', 'getattr', 'setattr',
    'isinstance', 'object', 'dict', 'vars', 'globals', 'int', 'hasattr',
    'type', 'zip', 'tuple', 'slice', 'iter', 'reversed', 'next', 'float',
    'enumerate', 'exec', 'repr', 'min',
    'MemoryError', 'RecursionError', 'RuntimeError', 'OSError', 'ValueError',
    'NameError', 'UnboundLocalError', 'KeyError', 'Exception')


def _aliases(builtins_name):
    body = f"_b = {builtins_name}; "
    body += '; '.join(f"{name} = _b[{name!r}]" for name in _BUILTIN_NAMES)
    return body

_SAFE_TO_WITHHOLD = {
    'PUSH_CONST', 'LOAD_LOCAL', 'STORE_LOCAL', 'LOAD_GLOBAL', 'STORE_GLOBAL',
    'DUP', 'POP', 'ROT2',
    'ADD', 'SUB', 'MUL',
    'BITXOR', 'BITAND', 'BITOR', 'LSHIFT', 'RSHIFT',
    'NEG', 'INVERT', 'BOOL_NOT',
    'CMP_EQ', 'CMP_NE', 'CMP_LT', 'CMP_GT', 'CMP_LE', 'CMP_GE',
    'CMP_IS', 'CMP_ISNOT', 'CMP_IN',
    'BUILD_LIST', 'BUILD_TUPLE', 'BUILD_DICT',
    'UNPACK', 'BUILD_SLICE',
    'ITER_NEW',
    'REG_LOAD', 'REG_STORE', 'REG_PUSH', 'REG_POP',
    'REG_MOV', 'REG_ADD', 'REG_SUB',
    'XFER_PUSH_SHARED', 'XFER_POP_SHARED',
    'LOAD_ADD', 'LOAD_SUB', 'PUSH_STORE', 'LOAD2', 'DUP_STORE', 'LOAD_CMP',
    'NOP',
}


def vm_obfuscate_function(func_source, func_name, vm_count=0, builtins_name=None,
                           module_names=None):
    from vm_compiler import VMCompiler, OP, _NO_OPERAND, _U8_OPERAND, _U16_OPERAND, _U8U8_OPERAND
    from vm_crypto import (xtea_encrypt_bytes, derive_vm_key, MASK64,
                           vm_integrity, derive_bind_byte)
    from vm_interp import generate_opcode_table, generate_chain_seed
    from vm_splitter import split_instructions
    from vm_compound import fuse_opcodes

    tree = ast.parse(func_source)
    func_def = tree.body[0]
    if func_def.decorator_list:
        return None
    compiler = VMCompiler()
    result = compiler.compile_function(func_def, module_names)

    if result is None or len(result.code) == 0:
        return None
    # operands are u8; decline instead of silently truncating
    if len(result.constants) > 256 or len(result.names) > 256 or result.num_locals > 256:
        return None
    if not _fits_limits(result.ir):
        return None

    master_seed = random.randint(0, MASK64)
    siphash_key = bytes(random.randint(0, 255) for _ in range(16))
    mac_key = bytes(random.randint(0, 255) for _ in range(32))
    chain_key = bytes(random.randint(0, 255) for _ in range(32))

    # try/except and loops stay in one VM; the splitter cannot safely spread
    # a back-edge across dispatch entries
    has_try = any(instr[0] in ('SETUP_EXCEPT', 'POP_EXCEPT', 'RERAISE') for instr in result.ir)
    n_vms = 1 if (has_try or result.has_loop) else (vm_count if vm_count >= 1 else random.randint(3, 5))
    rng = random.Random(master_seed)

    split = split_instructions(result.ir, n_vms, rng)
    n_vms = len(split.segments)

    vm_data = []
    all_ops = dict(OP)
    from vm_isa import XFER_OPS, REG_OPS, POLY_OPS
    all_ops.update(XFER_OPS)
    all_ops.update(REG_OPS)
    all_ops.update(POLY_OPS)

    from vm_isa import generate_compound_set
    compounds = generate_compound_set(rng, count=2)
    for cname, cinfo in compounds.items():
        all_ops[cname] = cinfo['byte']

    for vm_id in range(n_vms):
        segment_ir = split.segments[vm_id]
        if not segment_ir:
            segment_ir = [('HALT',)]

        segment_ir = fuse_opcodes(segment_ir, compounds, rng)
        if rng.random() < 0.4:
            segment_ir = _insert_nop_padding(segment_ir, rng)
        segment_ir = _insert_morph_preamble(segment_ir, rng)
        used = set(instr[0] for instr in segment_ir if instr[0] != 'LABEL')

        bytecode = _resolve_segment(segment_ir, all_ops, _NO_OPERAND, _U8_OPERAND, _U16_OPERAND, _U8U8_OPERAND)

        perm_seed = master_seed ^ (vm_id * 0x9E3779B9)
        opcode_table = generate_opcode_table(perm_seed)
        inverse_table = [0] * 256
        for i, logical in enumerate(opcode_table):
            inverse_table[logical] = i
        permuted_bytecode = _apply_permutation(bytecode, segment_ir, all_ops,
                                                inverse_table, _NO_OPERAND, _U8_OPERAND, _U16_OPERAND, _U8U8_OPERAND)
        # MORPH encoding depends on an integrity-derived byte. To avoid a
        # fixed-point equation, the segment tag is computed over the raw
        # bytecode with the MORPH mask/target bytes zeroed; those bytes are
        # still covered by the chained tag below.
        morph_sites = [(pos + 3, target) for pos, target, _raw in
                       _iter_morph_sites(permuted_bytecode, segment_ir, all_ops,
                                         _NO_OPERAND, _U8_OPERAND, _U16_OPERAND,
                                         _U8U8_OPERAND)]
        chain_seed = generate_chain_seed(master_seed ^ (vm_id * 0x1337CAFE))
        encrypted_raw = _chain_encrypt(permuted_bytecode, chain_seed[:])
        zeroed = bytearray(encrypted_raw)
        for mask_pos, target in morph_sites:
            zeroed[mask_pos] = 0
            if target < len(zeroed):
                zeroed[target] = 0
        integrity = vm_integrity(mac_key, vm_id, bytes(zeroed))
        bind = derive_bind_byte(integrity)
        plain_bytecode = _apply_morph_corruption(
            permuted_bytecode, segment_ir, all_ops,
            _NO_OPERAND, _U8_OPERAND, _U16_OPERAND, _U8U8_OPERAND,
            mask_key=bind)
        encrypted_code = _chain_encrypt(plain_bytecode, chain_seed[:])
        xtea_key = derive_vm_key(master_seed, siphash_key, vm_id)
        xtea_encrypted = xtea_encrypt_bytes(encrypted_code, xtea_key)

        vm_data.append({
            'vm_id': vm_id,
            'opcode_table': opcode_table,
            # the runtime keystream seed is bound to the integrity tag, so
            # patching the bytecode yields garbage instead of just a failed check
            'chain_seed': [word ^ int.from_bytes(integrity[:8], 'little') for word in chain_seed],
            'xtea_key': xtea_key,
            'bytecode': list(xtea_encrypted),
            'plain_bytecode': list(plain_bytecode),
            'integrity': integrity,
            'morph_sites': morph_sites,
            'mask_key': bind,
            'code_len': len(encrypted_code),
            'used_ops': used,
        })

    if builtins_name is None:
        builtins_name = "__import__('builtins').__dict__"

    interp_src, vm_name = _generate_multi_interp(
        vm_data=vm_data,
        opcode_defs=all_ops,
        mac_key=mac_key,
        chain_key=chain_key,
        constants=result.constants,
        names=result.names,
        num_locals=result.num_locals,
        num_args=result.num_args,
        dispatch_order=split.dispatch_order,
        n_shared_stacks=split.n_shared_stacks,
        builtins_name=builtins_name,
    )

    func_ast = ast.parse(func_source)
    func_def = func_ast.body[0]
    params, returns, call_args = _build_signature(func_def)
    ret = f' -> {returns}' if returns else ''
    wrapper = (
        f"{interp_src}\n"
        f"def {func_name}({params}){ret}:\n"
        f"    return {vm_name}({call_args})\n"
    )
    return wrapper


def _fits_limits(ir):
    counted = {'BUILD_LIST': 1, 'BUILD_TUPLE': 1, 'BUILD_DICT': 1,
               'UNPACK': 1, 'CALL_FUNC': 1}
    for instr in ir:
        op = instr[0]
        if op in counted and len(instr) > 1 and instr[1] > 255:
            return False
        if op == 'CALL_METHOD' and len(instr) > 2 and instr[2] > 255:
            return False
    return True


def _const_repr(value):
    if isinstance(value, float):
        if math.isnan(value):
            return "float('nan')"
        if math.isinf(value):
            return "float('inf')" if value > 0 else "float('-inf')"
    return repr(value)


def _consts_repr(constants):
    return '[' + ', '.join(_const_repr(value) for value in constants) + ']'


def _build_signature(func_def):
    posonly = list(func_def.args.posonlyargs)
    normal = list(func_def.args.args)
    combined = posonly + normal
    defaults = [ast.unparse(d) for d in func_def.args.defaults]
    first_default = len(combined) - len(defaults)

    def fmt(arg):
        return arg.arg if arg.annotation is None else f"{arg.arg}: {ast.unparse(arg.annotation)}"

    parts = []
    for i, arg in enumerate(combined):
        if i >= first_default:
            parts.append(f"{fmt(arg)}={defaults[i - first_default]}")
        else:
            parts.append(fmt(arg))
    if posonly:
        parts.insert(len(posonly), '/')
    kwonly = list(zip(func_def.args.kwonlyargs, func_def.args.kw_defaults))
    if kwonly:
        parts.append('*')
        for arg, default in kwonly:
            parts.append(fmt(arg) if default is None else f"{fmt(arg)}={ast.unparse(default)}")

    returns = ast.unparse(func_def.returns) if func_def.returns else None
    call_args = ', '.join([a.arg for a in combined] + [a.arg for a, _ in kwonly])
    return ', '.join(parts), returns, call_args


def _resolve_segment(ir, op_map, no_op, u8_op, u16_op, u8u8_op):
    xfer_no = {'VM_YIELD', 'HALT', 'NOP', 'POP_EXCEPT'}
    xfer_u8 = {'XFER_PUSH_SHARED', 'XFER_POP_SHARED',
                'REG_PUSH', 'REG_POP',
                'LOAD_ADD', 'LOAD_SUB', 'DUP_STORE', 'LOAD_CMP'}
    xfer_u16 = {'SETUP_EXCEPT'}
    reg_u8u8 = {'REG_LOAD', 'REG_STORE', 'REG_MOV', 'REG_ADD', 'REG_SUB',
                 'PUSH_STORE', 'LOAD2'}

    label_offsets = {}
    offset = 0
    for instr in ir:
        if instr[0] == 'LABEL':
            label_offsets[instr[1]] = offset
            continue
        op = instr[0]
        if op == 'MORPH':
            offset += 4  # opcode + u16 target + u8 mask
        elif op in no_op or op in xfer_no:
            offset += 1
        elif op in u8_op or op in xfer_u8:
            offset += 2
        elif op in u16_op or op in xfer_u16:
            offset += 3
        elif op in u8u8_op or op in reg_u8u8:
            offset += 3
        else:
            offset += 1

    out = bytearray()
    for instr in ir:
        if instr[0] == 'LABEL':
            continue
        op = instr[0]
        if op not in op_map:
            continue
        out.append(op_map[op])
        if op == 'MORPH':
            target = instr[1]
            if isinstance(target, str):
                target = label_offsets.get(target, 0)
            if target > 0xFFFF:
                raise ValueError('vm offset out of range')
            out.extend(struct.pack('<H', target))
            out.append(instr[2] & 0xFF)  # mask
        elif op in u8_op or op in xfer_u8:
            out.append(instr[1] & 0xFF)
        elif op in u16_op or op in xfer_u16:
            target = instr[1]
            if isinstance(target, str):
                target = label_offsets.get(target, 0)
            if target > 0xFFFF:
                raise ValueError('vm offset out of range')
            out.extend(struct.pack('<H', target))
        elif op in u8u8_op or op in reg_u8u8:
            out.append(instr[1] & 0xFF)
            out.append(instr[2] & 0xFF)

    return bytes(out)


def _apply_permutation(bytecode, ir, op_map, inverse_table, no_op, u8_op, u16_op, u8u8_op):
    xfer_no = {'VM_YIELD', 'HALT', 'POP_EXCEPT'}
    xfer_u8 = {'XFER_PUSH_SHARED', 'XFER_POP_SHARED',
                'REG_PUSH', 'REG_POP',
                'LOAD_ADD', 'LOAD_SUB', 'DUP_STORE', 'LOAD_CMP'}
    xfer_u16 = {'SETUP_EXCEPT'}
    reg_u8u8 = {'REG_LOAD', 'REG_STORE', 'REG_MOV', 'REG_ADD', 'REG_SUB',
                 'PUSH_STORE', 'LOAD2'}

    out = bytearray(bytecode)
    pos = 0
    for instr in ir:
        if instr[0] == 'LABEL':
            continue
        op = instr[0]
        if op not in op_map or pos >= len(out):
            continue
        # permute the opcode byte
        out[pos] = inverse_table[out[pos]] & 0xFF
        if op == 'MORPH':
            pos += 4
        elif op in no_op or op in xfer_no:
            pos += 1
        elif op in u8_op or op in xfer_u8:
            pos += 2
        elif op in u16_op or op in xfer_u16:
            pos += 3
        elif op in u8u8_op or op in reg_u8u8:
            pos += 3
        else:
            pos += 1
    return bytes(out)


def _insert_morph_preamble(ir, rng):
    """Prepend MORPH instructions that XOR-corrupt later opcode bytes."""
    candidates = []
    for i, instr in enumerate(ir):
        if instr[0] not in ('LABEL', 'MORPH', 'HALT', 'VM_YIELD', 'NOP',
                             'SETUP_EXCEPT', 'POP_EXCEPT'):
            candidates.append(i)
    half = len(candidates) // 2
    if half < 2:
        return ir
    targets = candidates[half:]
    n_morphs = min(rng.randint(2, 4), len(targets))
    chosen = rng.sample(targets, n_morphs)

    morph_preamble = []
    new_ir = list(ir)
    offset = 0
    for idx, target_pos in enumerate(sorted(chosen)):
        label = f'_morph_t{idx}'
        mask = rng.randint(1, 255)
        new_ir.insert(target_pos + offset, ('LABEL', label))
        offset += 1
        morph_preamble.append(('MORPH', label, mask))
    return morph_preamble + new_ir


def _iter_morph_sites(bytecode, ir, op_map, no_op, u8_op, u16_op, u8u8_op):
    """Yield ``(morph_offset, target, raw_mask)`` for each MORPH instruction."""
    xfer_no = {'VM_YIELD', 'HALT', 'NOP', 'POP_EXCEPT'}
    xfer_u8 = {'XFER_PUSH_SHARED', 'XFER_POP_SHARED',
                'REG_PUSH', 'REG_POP', 'LOAD_ADD', 'LOAD_SUB', 'DUP_STORE', 'LOAD_CMP'}
    xfer_u16 = {'SETUP_EXCEPT'}
    reg_u8u8 = {'REG_LOAD', 'REG_STORE', 'REG_MOV', 'REG_ADD', 'REG_SUB',
                 'PUSH_STORE', 'LOAD2'}

    pos = 0
    for instr in ir:
        if instr[0] == 'LABEL':
            continue
        op = instr[0]
        if op not in op_map:
            continue
        if op == 'MORPH':
            target = bytecode[pos + 1] | (bytecode[pos + 2] << 8)
            raw = bytecode[pos + 3]
            yield pos, target, raw
            pos += 4
        elif op in no_op or op in xfer_no:
            pos += 1
        elif op in u8_op or op in xfer_u8:
            pos += 2
        elif op in u16_op or op in xfer_u16:
            pos += 3
        elif op in u8u8_op or op in reg_u8u8:
            pos += 3
        else:
            pos += 1


def _apply_morph_corruption(bytecode, ir, op_map, no_op, u8_op, u16_op, u8u8_op,
                            mask_key=0):
    """Pre-XOR MORPH target bytes so runtime MORPH restores them.

    The stored mask is XOR-bound with ``mask_key``; the target itself is
    corrupted with the raw mask, so the runtime needs the recovered key.
    """
    out = bytearray(bytecode)
    for pos, target, raw in _iter_morph_sites(bytecode, ir, op_map, no_op,
                                               u8_op, u16_op, u8u8_op):
        if target < len(out):
            out[target] ^= raw
        out[pos + 3] = raw ^ mask_key
    return bytes(out)


def _insert_nop_padding(ir, rng):
    safe_after = {'STORE_LOCAL', 'STORE_GLOBAL', 'POP', 'ADD', 'SUB', 'MUL',
                  'MOD', 'FLOORDIV', 'POW', 'BITXOR', 'BITAND', 'BITOR',
                  'NEG', 'INVERT', 'BOOL_NOT', 'CMP_EQ', 'CMP_NE', 'CMP_LT',
                  'CMP_GT', 'CMP_LE', 'CMP_GE', 'DUP', 'SUBSCRIPT',
                  'NOP', 'VM_YIELD'}
    out = []
    for instr in ir:
        out.append(instr)
        if instr[0] in safe_after and rng.random() < 0.15:
            n_nops = rng.randint(1, 2)
            for _ in range(n_nops):
                out.append(('NOP',))
    return out


def _chain_encrypt(code, chain_state):
    from vm_crypto import xoshiro256_next
    out = bytearray(len(code))
    state = list(chain_state)
    for i in range(len(code)):
        keystream = xoshiro256_next(state)
        out[i] = code[i] ^ (keystream & 0xFF)
    return bytes(out)


def _select_withheld_ops(opcode_defs, used_ops, fraction=0.3):
    candidates = [op for op in opcode_defs if op in _SAFE_TO_WITHHOLD and op in used_ops]
    if not candidates:
        return set()
    count = max(1, int(len(candidates) * fraction))
    withheld = set(random.sample(candidates, min(count, len(candidates))))
    decoys = [op for op in opcode_defs if op in _SAFE_TO_WITHHOLD
              and op not in used_ops and op not in withheld]
    if decoys:
        withheld.update(random.sample(decoys, min(2, len(decoys))))
    return withheld


def _make_dynamic_handler(op_name, func_name):
    """Generate handler function source. Returns new pc."""
    u8 = "d[p+1]"
    sig = f"def {func_name}(s,l,c,n,g,d,p,r,h,b,u):\n"

    arith = {'ADD':'+','SUB':'-','MUL':'*','MOD':'%','FLOORDIV':'//','POW':'**',
             'BITXOR':'^','BITAND':'&','BITOR':'|','LSHIFT':'<<','RSHIFT':'>>'}
    if op_name in arith:
        return sig + f" b=s.pop();a=s.pop();s.append(a{arith[op_name]}b);return p+1"

    cmps = {'CMP_EQ':'==','CMP_NE':'!=','CMP_LT':'<','CMP_GT':'>','CMP_LE':'<=','CMP_GE':'>=',
            'CMP_IS':' is ','CMP_ISNOT':' is not ','CMP_IN':' in '}
    if op_name in cmps:
        return sig + f" b=s.pop();a=s.pop();s.append(a{cmps[op_name]}b);return p+1"

    simple = {
        'PUSH_CONST': f" s.append(c[{u8}]);return p+2",
        'LOAD_LOCAL': f" t=d[p+1];v=l[t]\n if v is u:raise UnboundLocalError(\"cannot access local variable '%s'\" % t)\n s.append(v);return p+2",
        'STORE_LOCAL': f" l[{u8}]=s.pop();return p+2",
        'LOAD_GLOBAL': f" t=n[{u8}]\n if t in g:s.append(g[t])\n elif t in b:s.append(b[t])\n else:raise NameError(\"name '%s' is not defined\" % t)\n return p+2",
        'STORE_GLOBAL': f" g[n[{u8}]]=s.pop();return p+2",
        'DUP': " s.append(s[-1]);return p+1",
        'POP': " s.pop();return p+1",
        'ROT2': " s[-1],s[-2]=s[-2],s[-1];return p+1",
        'NEG': " s.append(-s.pop());return p+1",
        'INVERT': " s.append(~s.pop());return p+1",
        'BOOL_NOT': " s.append(not s.pop());return p+1",
        'SUBSCRIPT': " b=s.pop();a=s.pop();s.append(a[b]);return p+1",
        'STORE_SUBSCRIPT': " b=s.pop();a=s.pop();v=s.pop();a[b]=v;return p+1",
        'BUILD_SLICE': " b=s.pop();a=s.pop();s.append(slice(a,b));return p+1",
        'LOAD_ATTR': f" s.append(getattr(s.pop(),n[{u8}]));return p+2",
        'STORE_ATTR': f" v=s.pop();setattr(s.pop(),n[{u8}],v);return p+2",
        'UNPACK': f" t={u8};v=list(s.pop())\n if len(v)!=t:raise ValueError('unpack mismatch')\n s.extend(reversed(v));return p+2",
        'ITER_NEW': " s.append(iter(s.pop()));return p+1",
        'NOP': " return p+1",
        'REG_LOAD': " t=d[p+2];v=l[t]\n if v is u:raise UnboundLocalError('unbound')\n r[d[p+1]]=v;return p+3",
        'REG_STORE': " l[d[p+2]]=r[d[p+1]];return p+3",
        'REG_PUSH': f" s.append(r[{u8}]);return p+2",
        'REG_POP': f" r[{u8}]=s.pop();return p+2",
        'REG_MOV': " r[d[p+1]]=r[d[p+2]];return p+3",
        'REG_ADD': " r[d[p+1]]=r[d[p+1]]+r[d[p+2]];return p+3",
        'REG_SUB': " r[d[p+1]]=r[d[p+1]]-r[d[p+2]];return p+3",
        'XFER_PUSH_SHARED': f" h[{u8}].append(s.pop());return p+2",
        'XFER_POP_SHARED': f" s.append(h[{u8}].pop());return p+2",
        'LOAD_ADD': f" t={u8};v=l[t]\n if v is u:raise UnboundLocalError('unbound')\n s.append(v);b=s.pop();a=s.pop();s.append(a+b);return p+2",
        'LOAD_SUB': f" t={u8};v=l[t]\n if v is u:raise UnboundLocalError('unbound')\n s.append(v);b=s.pop();a=s.pop();s.append(a-b);return p+2",
        'PUSH_STORE': " l[d[p+2]]=c[d[p+1]];return p+3",
        'LOAD2': " t=d[p+1];v=l[t]\n if v is u:raise UnboundLocalError('unbound')\n s.append(v);t=d[p+2];v=l[t]\n if v is u:raise UnboundLocalError('unbound')\n s.append(v);return p+3",
        'DUP_STORE': f" s.append(s[-1]);l[{u8}]=s.pop();return p+2",
        'LOAD_CMP': f" t={u8};v=l[t]\n if v is u:raise UnboundLocalError('unbound')\n s.append(v);b=s.pop();a=s.pop();s.append(a<b);return p+2",
    }
    body = simple.get(op_name)
    if body is not None:
        return sig + body

    # multi-line (control flow)
    if op_name == 'BUILD_LIST':
        return sig + f" t={u8}\n if t:v=s[-t:];del s[-t:]\n else:v=[]\n s.append(v);return p+2"
    if op_name == 'BUILD_TUPLE':
        return sig + f" t={u8}\n if t:v=tuple(s[-t:]);del s[-t:]\n else:v=()\n s.append(v);return p+2"
    if op_name == 'BUILD_DICT':
        return sig + f" t={u8};v=" + "{}\n q=[(s.pop(),s.pop()) for _ in range(t)]\n for val,key in reversed(q):v[key]=val\n s.append(v);return p+2"

    return None


def _emit_trace_guard(append, builtins_name, decoy, indent):
    """Emit the gettrace/getprofile/sys.monitoring guard at ``indent``."""
    append(f"{indent}_gsys = {builtins_name}['__import__']('sys')")
    append(f"{indent}if getattr(_gsys, 'gettrace')() or getattr(_gsys, 'getprofile')():")
    append(f"{indent}    raise {decoy}()")
    append(f"{indent}_gmon = getattr(_gsys, 'monitoring', None)")
    append(f"{indent}if _gmon is not None:")
    append(f"{indent}    _ggt = getattr(_gmon, 'get_tool', None)")
    append(f"{indent}    if _ggt is not None:")
    append(f"{indent}        for _gti in range(6):")
    append(f"{indent}            if _ggt(_gti) is not None:")
    append(f"{indent}                raise {decoy}()")


def _compile_vm_code(vm_src, uid):
    """Compile the generated interpreter body and return _vm's code object."""
    module_code = compile(vm_src, '<maskpy-vm>', 'exec')
    for const in module_code.co_consts:
        if isinstance(const, types.CodeType) and const.co_name == f'_vm{uid}':
            return const
    raise RuntimeError('generated interpreter code object not found')


def _code_serializer_src(uid, builtins_name):
    """Emit a stable serializer for a code object and its constant table.

    Interpreter bytecode alone does not pin constants such as the dispatch
    plan, so the chain covers code, constants, names, locals, free/cell vars
    and the exception table. Line-number/name metadata is intentionally
    excluded: it differs between standalone build compilation and the final
    module but does not affect execution.
    """
    return '\n'.join([
        f"def _cser{uid}(_c):",
        f"    {_aliases(builtins_name)}",
        "    _parts = []",
        "    def _add(_x):",
        "        _parts.append(len(_x).to_bytes(4, 'little'))",
        "        _parts.append(_x)",
        "    _add(_c.co_code)",
        "    _add(repr((_c.co_argcount, _c.co_posonlyargcount, _c.co_kwonlyargcount,"
        " _c.co_nlocals, _c.co_stacksize)).encode())",
        "    _add(repr(_c.co_names).encode())",
        "    _add(repr(_c.co_varnames).encode())",
        "    _add(repr(_c.co_freevars).encode())",
        "    _add(repr(_c.co_cellvars).encode())",
        "    _add(getattr(_c, 'co_exceptiontable', b''))",
        "    for _k in _c.co_consts:",
        "        if hasattr(_k, 'co_code'):",
        f"            _add(_cser{uid}(_k))",
        "        else:",
        "            _add(repr(_k).encode())",
        "    return b''.join(_parts)",
    ])


def _generate_multi_interp(vm_data, opcode_defs, mac_key, chain_key, constants, names,
                            num_locals, num_args, dispatch_order,
                            n_shared_stacks, builtins_name):
    from vm_crypto import chain_tag
    uid = random.randint(100000000, 999999999)
    n_vms = len(vm_data)
    decoy = random.choice(['MemoryError', 'RecursionError', 'RuntimeError', 'OSError'])
    serializer_src = _code_serializer_src(uid, builtins_name)

    v = {k: f'_{k}{random.randint(10, 99)}' for k in [
        'a', 'b', 'val', 'tmp', 'bi', 'v0', 'v1', 'k', 'delta', 's',
        'op', 'sh', 'co', 'f', 'pc', 'code', 'stk', 'loc', 'consts',
        'names', 'gl', 'ot', 'cs', 'seg', 'seg_vm', 'seg_n', 'r',
        'shared', 'codes', 'pcs', 'stks', 'ots',
        'sent', 'bi', 'unb', 'q1', 'q2', 'q3']}

    lines = []
    _a = lines.append

    # xoshiro256**
    _a(f"def _xn{uid}({v['cs']}):")
    _a(f"    {_aliases(builtins_name)}")
    _a(f"    {v['r']} = ((((({v['cs']}[1] * 5) & 0xFFFFFFFFFFFFFFFF) << 7 | (({v['cs']}[1] * 5) & 0xFFFFFFFFFFFFFFFF) >> 57) & 0xFFFFFFFFFFFFFFFF) * 9) & 0xFFFFFFFFFFFFFFFF")
    _a(f"    {v['tmp']} = ({v['cs']}[1] << 17) & 0xFFFFFFFFFFFFFFFF")
    _a(f"    {v['cs']}[2] ^= {v['cs']}[0]; {v['cs']}[3] ^= {v['cs']}[1]; {v['cs']}[1] ^= {v['cs']}[2]; {v['cs']}[0] ^= {v['cs']}[3]")
    _a(f"    {v['cs']}[2] ^= {v['tmp']}; {v['cs']}[3] = (({v['cs']}[3] << 45) | ({v['cs']}[3] >> 19)) & 0xFFFFFFFFFFFFFFFF")
    _a(f"    return {v['r']}")

    # xtea decrypt
    _a(f"def _xd{uid}({v['v0']}, {v['v1']}, {v['k']}):")
    _a(f"    {_aliases(builtins_name)}")
    _a(f"    {v['delta']} = 0x9E3779B9; {v['s']} = ({v['delta']} * 32) & 0xFFFFFFFF")
    _a(f"    for _ in range(32):")
    _a(f"        {v['v1']} = ({v['v1']} - (((({v['v0']} << 4) ^ ({v['v0']} >> 5)) + {v['v0']}) ^ ({v['s']} + {v['k']}[({v['s']} >> 11) & 3]))) & 0xFFFFFFFF")
    _a(f"        {v['s']} = ({v['s']} - {v['delta']}) & 0xFFFFFFFF")
    _a(f"        {v['v0']} = ({v['v0']} - (((({v['v1']} << 4) ^ ({v['v1']} >> 5)) + {v['v1']}) ^ ({v['s']} + {v['k']}[{v['s']} & 3]))) & 0xFFFFFFFF")
    _a(f"    return {v['v0']}, {v['v1']}")

    # vm entry
    cache_var = f'_vcf{uid}'
    unb_global = f'_ub{uid}'
    _a(f"{unb_global} = {builtins_name}['object']()")

    # stable code-object serializer (shared by build-time tag and runtime check)
    lines.extend(serializer_src.splitlines())

    # one-time setup: decrypt bytecode, build opcode/handler tables
    _a(f"def _init{uid}():")
    _a(f"    {_aliases(builtins_name)}")
    _emit_trace_guard(_a, builtins_name, decoy, '    ')
    init_lines = []
    _i = init_lines.append

    # spaghetti init (real + decoy VMs interleaved)
    n_decoys = random.randint(1, 2)
    init_blocks = []

    for i, vd in enumerate(vm_data):
        block = []
        block.append(f"    _c{i} = bytearray()")
        block.append(f"    _ek{i} = {vd['xtea_key']!r}")
        block.append(f"    _ed{i} = {vd['bytecode']}")
        block.append(f"    for {v['bi']} in range(0, len(_ed{i}), 8):")
        block.append(f"        {v['v0']} = (_ed{i}[{v['bi']}]<<24)|(_ed{i}[{v['bi']}+1]<<16)|(_ed{i}[{v['bi']}+2]<<8)|_ed{i}[{v['bi']}+3]")
        block.append(f"        {v['v1']} = (_ed{i}[{v['bi']}+4]<<24)|(_ed{i}[{v['bi']}+5]<<16)|(_ed{i}[{v['bi']}+6]<<8)|_ed{i}[{v['bi']}+7]")
        block.append(f"        {v['v0']},{v['v1']} = _xd{uid}({v['v0']},{v['v1']},_ek{i})")
        block.append(f"        _c{i}.extend([({v['v0']}>>24)&0xFF,({v['v0']}>>16)&0xFF,({v['v0']}>>8)&0xFF,{v['v0']}&0xFF,({v['v1']}>>24)&0xFF,({v['v1']}>>16)&0xFF,({v['v1']}>>8)&0xFF,{v['v1']}&0xFF])")
        block.append(f"    _c{i} = _c{i}[:{vd['code_len']}]")
        block.append(f"    _cz{i} = bytearray(_c{i})")
        block.append(f"    for _mp in {list(vd['morph_sites'])!r}:")
        block.append(f"        if len(_mp) != 2 or _mp[0] < 0 or _mp[1] < 0 or _mp[0] >= len(_cz{i}) or _mp[1] >= len(_cz{i}): raise {decoy}()")
        block.append(f"        _cz{i}[_mp[0]] = 0")
        block.append(f"        _cz{i}[_mp[1]] = 0")
        block.append(f"    _iv{i} = {builtins_name}['__import__']('hmac').new({mac_key!r}, bytes([{i}]) + bytes(_cz{i}), {builtins_name}['__import__']('hashlib').sha256).digest()")
        block.append(f"    if not {builtins_name}['__import__']('hmac').compare_digest(_iv{i}, {bytes(vd['integrity'])!r}): raise {decoy}()")
        block.append(f"    _mb{i} = ((_iv{i}[0] % 255) + 1)")
        block.append(f"    _cs{i} = [w ^ int.from_bytes(_iv{i}[:8], 'little') for w in {vd['chain_seed']!r}]")
        block.append(f"    for {v['bi']} in range(len(_c{i})): _c{i}[{v['bi']}] ^= _xn{uid}(_cs{i}) & 0xFF")
        init_blocks.append((True, block))

    # decoy VMs
    for d in range(n_decoys):
        fake_id = n_vms + d
        fake_len = random.choice([8, 16, 24])
        fake_data = bytes(random.randint(0, 255) for _ in range(fake_len))
        fake_key = tuple(random.randint(0, 0xFFFFFFFF) for _ in range(4))
        block = []
        block.append(f"    _c{fake_id} = bytearray()")
        block.append(f"    _ek{fake_id} = {fake_key!r}")
        block.append(f"    _ed{fake_id} = {list(fake_data)}")
        block.append(f"    for {v['bi']} in range(0, len(_ed{fake_id}), 8):")
        block.append(f"        {v['v0']} = (_ed{fake_id}[{v['bi']}]<<24)|(_ed{fake_id}[{v['bi']}+1]<<16)|(_ed{fake_id}[{v['bi']}+2]<<8)|_ed{fake_id}[{v['bi']}+3]")
        block.append(f"        {v['v1']} = (_ed{fake_id}[{v['bi']}+4]<<24)|(_ed{fake_id}[{v['bi']}+5]<<16)|(_ed{fake_id}[{v['bi']}+6]<<8)|_ed{fake_id}[{v['bi']}+7]")
        block.append(f"        {v['v0']},{v['v1']} = _xd{uid}({v['v0']},{v['v1']},_ek{fake_id})")
        block.append(f"        _c{fake_id}.extend([({v['v0']}>>24)&0xFF,({v['v0']}>>16)&0xFF,({v['v0']}>>8)&0xFF,{v['v0']}&0xFF,({v['v1']}>>24)&0xFF,({v['v1']}>>16)&0xFF,({v['v1']}>>8)&0xFF,{v['v1']}&0xFF])")
        init_blocks.append((False, block))

    random.shuffle(init_blocks)
    for _, block in init_blocks:
        init_lines.extend(block)

    # per-VM withheld handlers and deterministic handler metadata
    vm_withheld = []
    vm_static_ops = []
    handler_sources = []
    handler_metas = []
    handler_keys = []
    handler_encrypted = []
    for i in range(n_vms):
        withheld = _select_withheld_ops(opcode_defs, vm_data[i].get('used_ops', set()))
        vm_withheld.append(withheld)
        vm_static_ops.append({k: val for k, val in opcode_defs.items() if k not in withheld})
        handler_code = ""
        handler_map = {}
        for idx, op_name in enumerate(sorted(withheld)):
            fname = f'_hf{i}_{idx}'
            hcode = _make_dynamic_handler(op_name, fname)
            if hcode is None:
                continue
            handler_code += hcode + '\n'
            handler_map[op_name] = (fname, opcode_defs[op_name])
        if handler_code:
            key = bytes(random.randint(1, 255) for _ in range(16))
            encrypted = [b ^ key[j % len(key)] for j, b in enumerate(handler_code.encode())]
        else:
            key = b''
            encrypted = []
        handler_sources.append(handler_code.encode())
        handler_metas.append([(oval, fname) for fname, oval in handler_map.values()])
        handler_keys.append(key)
        handler_encrypted.append(encrypted)

    for i in range(n_vms):
        _i(f"    _ot{i} = {list(vm_data[i]['opcode_table'])}")
        _i(f"    _hm{i} = {handler_metas[i]!r}")
        if handler_sources[i]:
            _i(f"    _ns{i} = {{}}")
            _i(f"    _ns{i}['__builtins__'] = {builtins_name}")
            key = handler_keys[i]
            _i(f"    _hs{i} = bytes(b ^ {key!r}[j % {len(key)}] for j, b in enumerate({handler_encrypted[i]}))")
        else:
            _i(f"    _hs{i} = b''")

    _i(f"    {v['consts']} = {_consts_repr(constants)}")
    _i(f"    {v['names']} = {names!r}")

    # interpreter body (generated separately so its co_code can be chained)
    vm_lines = []
    _v = vm_lines.append
    _v(f"{cache_var} = [None]")
    _v(f"def _vm{uid}(*{v['a']}):")
    _v(f"    {_aliases(builtins_name)}")
    _emit_trace_guard(_v, builtins_name, decoy, '    ')
    _v(f"    {v['sent']} = object()")
    _v(f"    {v['unb']} = {unb_global}")
    _v(f"    if {cache_var}[0] is None: {cache_var}[0] = _init{uid}()")
    _v(f"    _cb, _ots, _dhs, {v['consts']}, {v['names']}, _mbs = {cache_var}[0]")
    for i in range(n_vms):
        _v(f"    _c{i} = bytearray(_cb[{i}]); _ot{i} = _ots[{i}]; _dh{i} = _dhs[{i}]; _mb{i} = _mbs[{i}]")

    _v(f"    {v['shared']} = [[] for _ in range({n_shared_stacks})]")
    _v(f"    {v['loc']} = list({v['a']}[:{num_args}]) + [{v['unb']}] * {num_locals - num_args}")
    _v(f"    {v['gl']} = {builtins_name}['globals']()")
    _v(f"    {v['bi']} = {builtins_name}")

    for i in range(n_vms):
        _v(f"    _stk{i} = []")
        _v(f"    _pc{i} = 0")
        _v(f"    _regs{i} = [None] * 8")
        _v(f"    _eh{i} = []")

    # dispatch bookkeeping
    _v(f"    _segs = {dispatch_order!r}")
    seg_idx_var = f'_si{random.randint(10, 99)}'
    _v(f"    {seg_idx_var} = 0")

    _v(f"    for {v['seg_vm']}, {v['seg_n']} in _segs:")

    # polymorphic dispatch (array/dict rebuild their tables every instruction)
    dispatch_styles = [random.choice(['elif', 'tree']) for _ in range(n_vms)]

    for i in range(n_vms):
        ic = f'_ic{i}'
        kw = 'if' if i == 0 else 'elif'
        _v(f"        {kw} {v['seg_vm']} == {i}:")
        _v(f"            {ic} = 0")
        _v(f"            while _pc{i} < len(_c{i}):")
        _v(f"              try:")
        _v(f"                {ic} += 1")
        _v(f"                {v['op']} = _ot{i}[_c{i}[_pc{i}] & 0xFF]")

        if vm_withheld[i]:
            _v(f"                if {v['op']} in _dh{i}:")
            _v(f"                    _pc{i} = _dh{i}[{v['op']}](_stk{i}, {v['loc']}, {v['consts']}, {v['names']}, {v['gl']}, _c{i}, _pc{i}, _regs{i}, {v['shared']}, {v['bi']}, {v['unb']})")
            _v(f"                    continue")

        args = (vm_lines, v, f'_c{i}', f'_stk{i}', f'_pc{i}', f'_regs{i}',
                v['loc'], v['consts'], v['names'], v['gl'],
                v['shared'], vm_static_ops[i], uid)
        style = dispatch_styles[i]
        morph_bind = f'_mb{i}'
        if style == 'dict':
            _emit_dict_dispatch(*args, i, morph_bind=morph_bind)
        elif style == 'array':
            _emit_array_dispatch(*args, i, morph_bind=morph_bind)
        elif style == 'tree':
            _emit_tree_dispatch(*args, i, morph_bind=morph_bind)
        else:
            _emit_handlers(*args, morph_bind=morph_bind)

        _v(f"              except Exception as _exc:")
        _v(f"                if _eh{i}: _pc{i} = _eh{i}.pop(); _stk{i}.append(_exc)")
        _v(f"                else: raise")

    _v(f"        if len({v['loc']}) != {num_locals}: return None")
    _v(f"        {seg_idx_var} += 1")

    _v(f"    if {seg_idx_var} != len(_segs): return None")
    _v(f"    return _stk0[-1] if _stk0 else None")

    # build-time chain tag over everything _init will re-measure
    vm_code = _compile_vm_code('\n'.join(vm_lines), uid)
    serializer_ns = {}
    if builtins_name.isidentifier():
        serializer_ns[builtins_name] = __import__('builtins').__dict__
    exec(serializer_src, serializer_ns)
    vm_serialized = serializer_ns[f'_cser{uid}'](vm_code)
    entries = []
    for i in range(n_vms):
        entries.append({
            'integrity': vm_data[i]['integrity'],
            'bytecode': vm_data[i]['plain_bytecode'],
            'opcode_table': vm_data[i]['opcode_table'],
            'handler': handler_sources[i],
            'handler_meta': repr(handler_metas[i]).encode(),
            'morph_key': vm_data[i]['mask_key'],
        })
    tag = chain_tag(chain_key, entries, repr(constants).encode(),
                    repr(names).encode(), vm_serialized)

    _i(f"    _h = {builtins_name}['__import__']('hmac').new({chain_key!r}, b'MASKPY-CHAIN-v1', {builtins_name}['__import__']('hashlib').sha256)")
    for i in range(n_vms):
        _i(f"    _h.update(len(_iv{i}).to_bytes(4, 'little')); _h.update(_iv{i})")
        _i(f"    _h.update(len(_c{i}).to_bytes(4, 'little')); _h.update(bytes(_c{i}))")
        _i(f"    _h.update(len(_ot{i}).to_bytes(4, 'little')); _h.update(bytes(_ot{i}))")
        _i(f"    _h.update(len(_hs{i}).to_bytes(4, 'little')); _h.update(_hs{i})")
        _i(f"    _hmr{i} = {builtins_name}['repr'](_hm{i}).encode()")
        _i(f"    _h.update(len(_hmr{i}).to_bytes(4, 'little')); _h.update(_hmr{i})")
        _i(f"    _h.update(bytes([_mb{i}]))")
    for key in (v['consts'], v['names']):
        _i(f"    _tr = {builtins_name}['repr']({key}).encode()")
        _i(f"    _h.update(len(_tr).to_bytes(4, 'little')); _h.update(_tr)")
    _i(f"    _vc = _cser{uid}(_vm{uid}.__code__)")
    _i(f"    _h.update(len(_vc).to_bytes(4, 'little')); _h.update(_vc)")
    _i(f"    if not {builtins_name}['__import__']('hmac').compare_digest(_h.digest(), {tag!r}): raise {decoy}()")

    for i in range(n_vms):
        if handler_sources[i]:
            _i(f"    exec(_hs{i}.decode(), _ns{i})")
            dh_entries = ', '.join(f"{oval}: _ns{i}['{fname}']"
                                   for oval, fname in handler_metas[i])
            _i(f"    _dh{i} = {{{dh_entries}}}")
        else:
            _i(f"    _dh{i} = {{}}")

    cs_list = ', '.join(f'bytes(_c{j})' for j in range(n_vms))
    ots_list = ', '.join(f'_ot{j}' for j in range(n_vms))
    dhs_list = ', '.join(f'_dh{j}' for j in range(n_vms))
    mbs_list = ', '.join(f'_mb{j}' for j in range(n_vms))
    _i(f"    return ([{cs_list}], [{ots_list}], [{dhs_list}], {v['consts']}, {v['names']}, [{mbs_list}])")

    lines.extend(init_lines)
    lines.extend(vm_lines)

    return '\n'.join(lines), f'_vm{uid}'


def _emit_array_dispatch(lines, v, code, stk, pc, regs, loc, consts, names, gl, shared, op_defs, uid, vm_idx, morph_bind=None):
    """Array-indexed dispatch variant."""
    _a = lines.append
    arr = f'_ha{vm_idx}{random.randint(10,99)}'
    hi = f'_ai{vm_idx}{random.randint(10,99)}'
    sorted_ops = sorted(op_defs.items(), key=lambda x: x[1])
    #
    mapping = [255] * 256
    for idx, (_, op_val) in enumerate(sorted_ops):
        mapping[op_val] = idx
    _a(f"                {arr} = {mapping}")
    _a(f"                {hi} = {arr}[{v['op']}]")
    first = True
    for handler_idx, (op_name, _) in enumerate(sorted_ops):
        kw = 'if' if first else 'elif'
        first = False
        _a(f"                {kw} {hi} == {handler_idx}:")
        _gen_single_handler(lines, v, op_name, code, stk, pc, regs, loc, consts, names, gl, shared, uid, morph_bind=morph_bind)
    _a(f"                else: {pc} += 1")


def _emit_tree_dispatch(lines, v, code, stk, pc, regs, loc, consts, names, gl, shared, op_defs, uid, vm_idx, morph_bind=None):
    """Binary search tree dispatch variant."""
    _a = lines.append
    sorted_ops = sorted(op_defs.items(), key=lambda x: x[1])

    def emit_tree(ops, indent):
        hi = indent + '    '  # handler indent (one level deeper)
        if not ops:
            _a(f"{indent}{pc} += 1")
            return
        if len(ops) == 1:
            op_name, op_val = ops[0]
            _a(f"{indent}if {v['op']} == {op_val}:")
            _gen_single_handler(lines, v, op_name, code, stk, pc, regs, loc, consts, names, gl, shared, uid, indent=hi, morph_bind=morph_bind)
            _a(f"{indent}else: {pc} += 1")
            return
        mid = len(ops) // 2
        mid_val = ops[mid][1]
        _a(f"{indent}if {v['op']} < {mid_val}:")
        # left subtree
        left = [o for o in ops[:mid]]
        if len(left) == 1:
            op_name, op_val = left[0]
            _a(f"{hi}if {v['op']} == {op_val}:")
            _gen_single_handler(lines, v, op_name, code, stk, pc, regs, loc, consts, names, gl, shared, uid, indent=hi + '    ', morph_bind=morph_bind)
            _a(f"{hi}else: {pc} += 1")
        elif left:
            emit_tree(left, hi)
        else:
            _a(f"{hi}{pc} += 1")
        # right subtree (>= mid_val)
        _a(f"{indent}else:")
        right = ops[mid:]
        if len(right) == 1:
            op_name, op_val = right[0]
            _a(f"{hi}if {v['op']} == {op_val}:")
            _gen_single_handler(lines, v, op_name, code, stk, pc, regs, loc, consts, names, gl, shared, uid, indent=hi + '    ', morph_bind=morph_bind)
            _a(f"{hi}else: {pc} += 1")
        else:
            emit_tree(right, hi)

    emit_tree(sorted_ops, '                ')


def _emit_dict_dispatch(lines, v, code, stk, pc, regs, loc, consts, names, gl, shared, op_defs, uid, vm_idx, morph_bind=None):
    """Dict-based dispatch variant."""
    _a = lines.append
    #
    dt = f'_dt{vm_idx}{random.randint(10,99)}'
    hi = f'_hi{vm_idx}{random.randint(10,99)}'

    #
    sorted_ops = sorted(op_defs.items(), key=lambda x: x[1])
    mapping = {op_val: idx for idx, (_, op_val) in enumerate(sorted_ops)}
    _a(f"                {dt} = {mapping!r}")
    _a(f"                {hi} = {dt}.get({v['op']}, -1)")

    #
    first = True
    for handler_idx, (op_name, op_val) in enumerate(sorted_ops):
        kw = 'if' if first else 'elif'
        first = False
        _a(f"                {kw} {hi} == {handler_idx}:")
        # emit the same handler body — reuse _gen_single_handler
        _gen_single_handler(lines, v, op_name, code, stk, pc, regs, loc, consts, names, gl, shared, uid, morph_bind=morph_bind)
    _a(f"                else: {pc} += 1")


def _gen_single_handler(lines, v, op_name, code, stk, pc, regs, loc, consts, names, gl, shared, uid, indent='                    ', morph_bind=None):
    _a = lines.append
    I = indent  # shorthand
    morph_xor = f" ^ {morph_bind}" if morph_bind else ""

    def u8():
        return f"{code}[{pc}+1]"
    def u16():
        return f"({code}[{pc}+1] | ({code}[{pc}+2] << 8))"

    if op_name == 'PUSH_CONST':
        _a(f"{I}{stk}.append({consts}[{u8()}]); {pc} += 2")
    elif op_name == 'LOAD_LOCAL':
        _a(f"{I}{v['tmp']} = {loc}[{u8()}]")
        _a(f"{I}if {v['tmp']} is {v['unb']}: raise UnboundLocalError(\"cannot access local variable\")")
        _a(f"{I}{stk}.append({v['tmp']}); {pc} += 2")
    elif op_name == 'STORE_LOCAL':
        _a(f"{I}{loc}[{u8()}] = {stk}.pop(); {pc} += 2")
    elif op_name == 'LOAD_GLOBAL':
        _a(f"{I}{v['tmp']} = {names}[{u8()}]")
        _a(f"{I}if {v['tmp']} in {gl}: {stk}.append({gl}[{v['tmp']}])")
        _a(f"{I}elif {v['tmp']} in {v['bi']}: {stk}.append({v['bi']}[{v['tmp']}])")
        _a(f"{I}else: raise NameError(\"name '%s' is not defined\" % {v['tmp']})")
        _a(f"{I}{pc} += 2")
    elif op_name == 'STORE_GLOBAL':
        _a(f"{I}{gl}[{names}[{u8()}]] = {stk}.pop(); {pc} += 2")
    elif op_name == 'DUP':
        _a(f"{I}{stk}.append({stk}[-1]); {pc} += 1")
    elif op_name == 'POP':
        _a(f"{I}{stk}.pop(); {pc} += 1")
    elif op_name == 'ROT2':
        _a(f"{I}{stk}[-1], {stk}[-2] = {stk}[-2], {stk}[-1]; {pc} += 1")
    elif op_name in ('ADD','SUB','MUL','MOD','FLOORDIV','POW','BITXOR','BITAND','BITOR','LSHIFT','RSHIFT'):
        py_op = {'ADD':'+','SUB':'-','MUL':'*','MOD':'%','FLOORDIV':'//','POW':'**',
                  'BITXOR':'^','BITAND':'&','BITOR':'|','LSHIFT':'<<','RSHIFT':'>>'}[op_name]
        _a(f"{I}{v['b']} = {stk}.pop(); {v['a']} = {stk}.pop(); {stk}.append({v['a']} {py_op} {v['b']}); {pc} += 1")
    elif op_name == 'NEG':
        _a(f"{I}{stk}.append(-{stk}.pop()); {pc} += 1")
    elif op_name == 'INVERT':
        _a(f"{I}{stk}.append(~{stk}.pop()); {pc} += 1")
    elif op_name == 'BOOL_NOT':
        _a(f"{I}{stk}.append(not {stk}.pop()); {pc} += 1")
    elif op_name in ('CMP_EQ','CMP_NE','CMP_LT','CMP_GT','CMP_LE','CMP_GE','CMP_IS','CMP_ISNOT','CMP_IN'):
        py_op = {'CMP_EQ':'==','CMP_NE':'!=','CMP_LT':'<','CMP_GT':'>','CMP_LE':'<=','CMP_GE':'>=',
                  'CMP_IS':'is','CMP_ISNOT':'is not','CMP_IN':'in'}[op_name]
        _a(f"{I}{v['b']} = {stk}.pop(); {v['a']} = {stk}.pop(); {stk}.append({v['a']} {py_op} {v['b']}); {pc} += 1")
    elif op_name == 'JMP':
        _a(f"{I}{pc} = {u16()}")
    elif op_name == 'JT':
        _a(f"{I}{pc} = {u16()} if {stk}.pop() else {pc} + 3")
    elif op_name == 'JF':
        _a(f"{I}{pc} = {u16()} if not {stk}.pop() else {pc} + 3")
    elif op_name == 'CALL_FUNC':
        _a(f"{I}{v['tmp']} = {u8()}")
        _a(f"{I}if {v['tmp']}: {v['val']} = {stk}[-{v['tmp']}:]; del {stk}[-{v['tmp']}:]")
        _a(f"{I}else: {v['val']} = []")
        _a(f"{I}{stk}.append({stk}.pop()(*{v['val']})); {pc} += 2")
    elif op_name == 'CALL_METHOD':
        _a(f"{I}{v['tmp']} = {code}[{pc}+2]")
        _a(f"{I}{v['val']} = [{stk}.pop() for _ in range({v['tmp']})][::-1]")
        _a(f"{I}{stk}.append(getattr({stk}.pop(), {names}[{code}[{pc}+1]])(*{v['val']})); {pc} += 3")
    elif op_name == 'LOAD_ATTR':
        _a(f"{I}{stk}.append(getattr({stk}.pop(), {names}[{u8()}])); {pc} += 2")
    elif op_name == 'STORE_ATTR':
        _a(f"{I}{v['val']} = {stk}.pop(); setattr({stk}.pop(), {names}[{u8()}], {v['val']}); {pc} += 2")
    elif op_name == 'BUILD_LIST':
        _a(f"{I}{v['tmp']} = {u8()}")
        _a(f"{I}if {v['tmp']}: {v['val']} = {stk}[-{v['tmp']}:]; del {stk}[-{v['tmp']}:]")
        _a(f"{I}else: {v['val']} = []")
        _a(f"{I}{stk}.append({v['val']}); {pc} += 2")
    elif op_name == 'BUILD_TUPLE':
        _a(f"{I}{v['tmp']} = {u8()}")
        _a(f"{I}if {v['tmp']}: {v['val']} = tuple({stk}[-{v['tmp']}:]); del {stk}[-{v['tmp']}:]")
        _a(f"{I}else: {v['val']} = ()")
        _a(f"{I}{stk}.append({v['val']}); {pc} += 2")
    elif op_name == 'BUILD_DICT':
        _a(f"{I}{v['tmp']} = {u8()}; {v['val']} = {{}}")
        _a(f"{I}{v['q1']} = [({stk}.pop(), {stk}.pop()) for _ in range({v['tmp']})]")
        _a(f"{I}for {v['q2']}, {v['q3']} in reversed({v['q1']}): {v['val']}[{v['q3']}] = {v['q2']}")
        _a(f"{I}{stk}.append({v['val']}); {pc} += 2")
    elif op_name == 'SUBSCRIPT':
        _a(f"{I}{v['b']} = {stk}.pop(); {v['a']} = {stk}.pop(); {stk}.append({v['a']}[{v['b']}]); {pc} += 1")
    elif op_name == 'STORE_SUBSCRIPT':
        _a(f"{I}{v['b']} = {stk}.pop(); {v['a']} = {stk}.pop(); {v['val']} = {stk}.pop(); {v['a']}[{v['b']}] = {v['val']}; {pc} += 1")
    elif op_name == 'UNPACK':
        _a(f"{I}{v['val']} = list({stk}.pop())")
        _a(f"{I}if len({v['val']}) != {u8()}: raise ValueError('unpack mismatch')")
        _a(f"{I}{stk}.extend(reversed({v['val']})); {pc} += 2")
    elif op_name == 'BUILD_SLICE':
        _a(f"{I}{v['b']} = {stk}.pop(); {v['a']} = {stk}.pop(); {stk}.append(slice({v['a']}, {v['b']})); {pc} += 1")
    elif op_name == 'ITER_NEW':
        _a(f"{I}{stk}.append(iter({stk}.pop())); {pc} += 1")
    elif op_name == 'ITER_NEXT':
        _a(f"{I}{v['val']} = next({stk}[-1], {v['sent']})")
        _a(f"{I}if {v['val']} is {v['sent']}: {stk}.pop(); {pc} = {u16()}")
        _a(f"{I}else: {stk}.append({v['val']}); {pc} += 3")
    elif op_name == 'RET':
        _a(f"{I}return {stk}.pop()")
    elif op_name == 'HALT':
        _a(f"{I}return {stk}[-1] if {stk} else None")
    elif op_name == 'XFER_PUSH_SHARED':
        _a(f"{I}{shared}[{u8()}].append({stk}.pop()); {pc} += 2")
    elif op_name == 'XFER_POP_SHARED':
        _a(f"{I}{stk}.append({shared}[{u8()}].pop()); {pc} += 2")
    elif op_name == 'VM_YIELD':
        _a(f"{I}{pc} += 1; break")
    elif op_name == 'REG_LOAD':
        _a(f"{I}{v['tmp']} = {loc}[{code}[{pc}+2]]")
        _a(f"{I}if {v['tmp']} is {v['unb']}: raise UnboundLocalError(\"cannot access local variable\")")
        _a(f"{I}{regs}[{code}[{pc}+1]] = {v['tmp']}; {pc} += 3")
    elif op_name == 'REG_STORE':
        _a(f"{I}{loc}[{code}[{pc}+2]] = {regs}[{code}[{pc}+1]]; {pc} += 3")
    elif op_name == 'REG_PUSH':
        _a(f"{I}{stk}.append({regs}[{u8()}]); {pc} += 2")
    elif op_name == 'REG_POP':
        _a(f"{I}{regs}[{u8()}] = {stk}.pop(); {pc} += 2")
    elif op_name == 'REG_MOV':
        _a(f"{I}{regs}[{code}[{pc}+1]] = {regs}[{code}[{pc}+2]]; {pc} += 3")
    elif op_name == 'REG_ADD':
        _a(f"{I}{regs}[{code}[{pc}+1]] = {regs}[{code}[{pc}+1]] + {regs}[{code}[{pc}+2]]; {pc} += 3")
    elif op_name == 'REG_SUB':
        _a(f"{I}{regs}[{code}[{pc}+1]] = {regs}[{code}[{pc}+1]] - {regs}[{code}[{pc}+2]]; {pc} += 3")
    elif op_name in ('LOAD_ADD', 'LOAD_SUB'):
        py_op = '+' if op_name == 'LOAD_ADD' else '-'
        _a(f"{I}{v['tmp']} = {loc}[{u8()}]")
        _a(f"{I}if {v['tmp']} is {v['unb']}: raise UnboundLocalError(\"cannot access local variable\")")
        _a(f"{I}{stk}.append({v['tmp']}); {v['b']} = {stk}.pop(); {v['a']} = {stk}.pop(); {stk}.append({v['a']} {py_op} {v['b']}); {pc} += 2")
    elif op_name == 'PUSH_STORE':
        _a(f"{I}{loc}[{code}[{pc}+2]] = {consts}[{code}[{pc}+1]]; {pc} += 3")
    elif op_name == 'LOAD2':
        _a(f"{I}{v['tmp']} = {loc}[{code}[{pc}+1]]")
        _a(f"{I}if {v['tmp']} is {v['unb']}: raise UnboundLocalError(\"cannot access local variable\")")
        _a(f"{I}{stk}.append({v['tmp']}); {v['tmp']} = {loc}[{code}[{pc}+2]]")
        _a(f"{I}if {v['tmp']} is {v['unb']}: raise UnboundLocalError(\"cannot access local variable\")")
        _a(f"{I}{stk}.append({v['tmp']}); {pc} += 3")
    elif op_name == 'DUP_STORE':
        _a(f"{I}{stk}.append({stk}[-1]); {loc}[{u8()}] = {stk}.pop(); {pc} += 2")
    elif op_name == 'LOAD_CMP':
        _a(f"{I}{v['tmp']} = {loc}[{u8()}]")
        _a(f"{I}if {v['tmp']} is {v['unb']}: raise UnboundLocalError(\"cannot access local variable\")")
        _a(f"{I}{stk}.append({v['tmp']}); {v['b']} = {stk}.pop(); {v['a']} = {stk}.pop(); {stk}.append({v['a']} < {v['b']}); {pc} += 2")
    elif op_name == 'NOP':
        _a(f"{I}{pc} += 1")
    elif op_name == 'SETUP_EXCEPT':
        eh_var = regs.replace('_regs', '_eh')
        _a(f"{I}{eh_var}.append({code}[{pc}+1] | ({code}[{pc}+2] << 8)); {pc} += 3")
    elif op_name == 'POP_EXCEPT':
        eh_var = regs.replace('_regs', '_eh')
        _a(f"{I}{eh_var}.pop(); {pc} += 1")
    elif op_name == 'RERAISE':
        _a(f"{I}raise {stk}.pop()")
    elif op_name == 'MORPH':
        _a(f"{I}{v['tmp']} = {code}[{pc}+1] | ({code}[{pc}+2] << 8); {code}[{v['tmp']}] ^= {code}[{pc}+3]{morph_xor}; {pc} += 4")
    else:
        _a(f"{I}{pc} += 1")


def _emit_handlers(lines, v, code, stk, pc, regs, loc, consts, names, gl, shared, op_defs, uid, morph_bind=None):
    _a = lines.append
    morph_xor = f" ^ {morph_bind}" if morph_bind else ""

    def u8():
        return f"{code}[{pc}+1]"
    def u16():
        return f"({code}[{pc}+1] | ({code}[{pc}+2] << 8))"

    first = True
    for op_name, op_val in sorted(op_defs.items(), key=lambda x: x[1]):
        kw = 'if' if first else 'elif'
        first = False
        _a(f"                {kw} {v['op']} == {op_val}:")

        if op_name == 'PUSH_CONST':
            _a(f"                    {stk}.append({consts}[{u8()}]); {pc} += 2")
        elif op_name == 'LOAD_LOCAL':
            _a(f"                    {v['tmp']} = {loc}[{u8()}]")
            _a(f"                    if {v['tmp']} is {v['unb']}: raise UnboundLocalError(\"cannot access local variable\")")
            _a(f"                    {stk}.append({v['tmp']}); {pc} += 2")
        elif op_name == 'STORE_LOCAL':
            _a(f"                    {loc}[{u8()}] = {stk}.pop(); {pc} += 2")
        elif op_name == 'LOAD_GLOBAL':
            _a(f"                    {v['tmp']} = {names}[{u8()}]")
            _a(f"                    if {v['tmp']} in {gl}: {stk}.append({gl}[{v['tmp']}])")
            _a(f"                    elif {v['tmp']} in {v['bi']}: {stk}.append({v['bi']}[{v['tmp']}])")
            _a(f"                    else: raise NameError(\"name '%s' is not defined\" % {v['tmp']})")
            _a(f"                    {pc} += 2")
        elif op_name == 'STORE_GLOBAL':
            _a(f"                    {gl}[{names}[{u8()}]] = {stk}.pop(); {pc} += 2")
        elif op_name == 'DUP':
            _a(f"                    {stk}.append({stk}[-1]); {pc} += 1")
        elif op_name == 'POP':
            _a(f"                    {stk}.pop(); {pc} += 1")
        elif op_name == 'ROT2':
            _a(f"                    {stk}[-1], {stk}[-2] = {stk}[-2], {stk}[-1]; {pc} += 1")
        elif op_name in ('ADD', 'SUB', 'MUL', 'MOD', 'FLOORDIV', 'POW',
                          'BITXOR', 'BITAND', 'BITOR', 'LSHIFT', 'RSHIFT'):
            py_op = {'ADD':'+','SUB':'-','MUL':'*','MOD':'%','FLOORDIV':'//','POW':'**',
                      'BITXOR':'^','BITAND':'&','BITOR':'|','LSHIFT':'<<','RSHIFT':'>>'}[op_name]
            _a(f"                    {v['b']} = {stk}.pop(); {v['a']} = {stk}.pop(); {stk}.append({v['a']} {py_op} {v['b']}); {pc} += 1")
        elif op_name == 'NEG':
            _a(f"                    {stk}.append(-{stk}.pop()); {pc} += 1")
        elif op_name == 'INVERT':
            _a(f"                    {stk}.append(~{stk}.pop()); {pc} += 1")
        elif op_name == 'BOOL_NOT':
            _a(f"                    {stk}.append(not {stk}.pop()); {pc} += 1")
        elif op_name in ('CMP_EQ','CMP_NE','CMP_LT','CMP_GT','CMP_LE','CMP_GE','CMP_IS','CMP_ISNOT','CMP_IN'):
            py_op = {'CMP_EQ':'==','CMP_NE':'!=','CMP_LT':'<','CMP_GT':'>',
                      'CMP_LE':'<=','CMP_GE':'>=','CMP_IS':'is','CMP_ISNOT':'is not','CMP_IN':'in'}[op_name]
            _a(f"                    {v['b']} = {stk}.pop(); {v['a']} = {stk}.pop(); {stk}.append({v['a']} {py_op} {v['b']}); {pc} += 1")
        elif op_name == 'JMP':
            _a(f"                    {pc} = {u16()}")
        elif op_name == 'JT':
            _a(f"                    {pc} = {u16()} if {stk}.pop() else {pc} + 3")
        elif op_name == 'JF':
            _a(f"                    {pc} = {u16()} if not {stk}.pop() else {pc} + 3")
        elif op_name == 'CALL_FUNC':
            _a(f"                    {v['tmp']} = {u8()}")
            _a(f"                    if {v['tmp']}: {v['val']} = {stk}[-{v['tmp']}:]; del {stk}[-{v['tmp']}:]")
            _a(f"                    else: {v['val']} = []")
            _a(f"                    {stk}.append({stk}.pop()(*{v['val']})); {pc} += 2")
        elif op_name == 'CALL_METHOD':
            _a(f"                    {v['tmp']} = {code}[{pc}+2]")
            _a(f"                    {v['val']} = [{stk}.pop() for _ in range({v['tmp']})][::-1]")
            _a(f"                    {stk}.append(getattr({stk}.pop(), {names}[{code}[{pc}+1]])(*{v['val']})); {pc} += 3")
        elif op_name == 'LOAD_ATTR':
            _a(f"                    {stk}.append(getattr({stk}.pop(), {names}[{u8()}])); {pc} += 2")
        elif op_name == 'STORE_ATTR':
            _a(f"                    {v['val']} = {stk}.pop(); setattr({stk}.pop(), {names}[{u8()}], {v['val']}); {pc} += 2")
        elif op_name == 'BUILD_LIST':
            _a(f"                    {v['tmp']} = {u8()}")
            _a(f"                    if {v['tmp']}: {v['val']} = {stk}[-{v['tmp']}:]; del {stk}[-{v['tmp']}:]")
            _a(f"                    else: {v['val']} = []")
            _a(f"                    {stk}.append({v['val']}); {pc} += 2")
        elif op_name == 'BUILD_TUPLE':
            _a(f"                    {v['tmp']} = {u8()}")
            _a(f"                    if {v['tmp']}: {v['val']} = tuple({stk}[-{v['tmp']}:]); del {stk}[-{v['tmp']}:]")
            _a(f"                    else: {v['val']} = ()")
            _a(f"                    {stk}.append({v['val']}); {pc} += 2")
        elif op_name == 'BUILD_DICT':
            _a(f"                    {v['tmp']} = {u8()}; {v['val']} = {{}}")
            _a(f"                    {v['q1']} = [({stk}.pop(), {stk}.pop()) for _ in range({v['tmp']})]")
            _a(f"                    for {v['q2']}, {v['q3']} in reversed({v['q1']}): {v['val']}[{v['q3']}] = {v['q2']}")
            _a(f"                    {stk}.append({v['val']}); {pc} += 2")
        elif op_name == 'SUBSCRIPT':
            _a(f"                    {v['b']} = {stk}.pop(); {v['a']} = {stk}.pop(); {stk}.append({v['a']}[{v['b']}]); {pc} += 1")
        elif op_name == 'STORE_SUBSCRIPT':
            _a(f"                    {v['b']} = {stk}.pop(); {v['a']} = {stk}.pop(); {v['val']} = {stk}.pop(); {v['a']}[{v['b']}] = {v['val']}; {pc} += 1")
        elif op_name == 'UNPACK':
            _a(f"                    {v['val']} = list({stk}.pop())")
            _a(f"                    if len({v['val']}) != {u8()}: raise ValueError('unpack mismatch')")
            _a(f"                    {stk}.extend(reversed({v['val']})); {pc} += 2")
        elif op_name == 'BUILD_SLICE':
            _a(f"                    {v['b']} = {stk}.pop(); {v['a']} = {stk}.pop(); {stk}.append(slice({v['a']}, {v['b']})); {pc} += 1")
        elif op_name == 'ITER_NEW':
            _a(f"                    {stk}.append(iter({stk}.pop())); {pc} += 1")
        elif op_name == 'ITER_NEXT':
            _a(f"                    {v['val']} = next({stk}[-1], {v['sent']})")
            _a(f"                    if {v['val']} is {v['sent']}: {stk}.pop(); {pc} = {u16()}")
            _a(f"                    else: {stk}.append({v['val']}); {pc} += 3")
        elif op_name == 'RET':
            _a(f"                    return {stk}.pop()")
        elif op_name == 'HALT':
            _a(f"                    return {stk}[-1] if {stk} else None")
        #
        elif op_name == 'XFER_PUSH_SHARED':
            _a(f"                    {shared}[{u8()}].append({stk}.pop()); {pc} += 2")
        elif op_name == 'XFER_POP_SHARED':
            _a(f"                    {stk}.append({shared}[{u8()}].pop()); {pc} += 2")
        elif op_name == 'VM_YIELD':
            _a(f"                    {pc} += 1; break")
        #
        elif op_name == 'REG_LOAD':
            _a(f"                    {v['tmp']} = {loc}[{code}[{pc}+2]]")
            _a(f"                    if {v['tmp']} is {v['unb']}: raise UnboundLocalError(\"cannot access local variable\")")
            _a(f"                    {regs}[{code}[{pc}+1]] = {v['tmp']}; {pc} += 3")
        elif op_name == 'REG_STORE':
            _a(f"                    {loc}[{code}[{pc}+2]] = {regs}[{code}[{pc}+1]]; {pc} += 3")
        elif op_name == 'REG_PUSH':
            _a(f"                    {stk}.append({regs}[{u8()}]); {pc} += 2")
        elif op_name == 'REG_POP':
            _a(f"                    {regs}[{u8()}] = {stk}.pop(); {pc} += 2")
        elif op_name == 'REG_MOV':
            _a(f"                    {regs}[{code}[{pc}+1]] = {regs}[{code}[{pc}+2]]; {pc} += 3")
        elif op_name == 'REG_ADD':
            _a(f"                    {regs}[{code}[{pc}+1]] = {regs}[{code}[{pc}+1]] + {regs}[{code}[{pc}+2]]; {pc} += 3")
        elif op_name == 'REG_SUB':
            _a(f"                    {regs}[{code}[{pc}+1]] = {regs}[{code}[{pc}+1]] - {regs}[{code}[{pc}+2]]; {pc} += 3")
        elif op_name == 'LOAD_ADD':
            _a(f"                    {v['tmp']} = {loc}[{u8()}]")
            _a(f"                    if {v['tmp']} is {v['unb']}: raise UnboundLocalError(\"cannot access local variable\")")
            _a(f"                    {stk}.append({v['tmp']}); {v['b']} = {stk}.pop(); {v['a']} = {stk}.pop(); {stk}.append({v['a']} + {v['b']}); {pc} += 2")
        elif op_name == 'LOAD_SUB':
            _a(f"                    {v['tmp']} = {loc}[{u8()}]")
            _a(f"                    if {v['tmp']} is {v['unb']}: raise UnboundLocalError(\"cannot access local variable\")")
            _a(f"                    {stk}.append({v['tmp']}); {v['b']} = {stk}.pop(); {v['a']} = {stk}.pop(); {stk}.append({v['a']} - {v['b']}); {pc} += 2")
        elif op_name == 'PUSH_STORE':
            _a(f"                    {loc}[{code}[{pc}+2]] = {consts}[{code}[{pc}+1]]; {pc} += 3")
        elif op_name == 'LOAD2':
            _a(f"                    {v['tmp']} = {loc}[{code}[{pc}+1]]")
            _a(f"                    if {v['tmp']} is {v['unb']}: raise UnboundLocalError(\"cannot access local variable\")")
            _a(f"                    {stk}.append({v['tmp']}); {v['tmp']} = {loc}[{code}[{pc}+2]]")
            _a(f"                    if {v['tmp']} is {v['unb']}: raise UnboundLocalError(\"cannot access local variable\")")
            _a(f"                    {stk}.append({v['tmp']}); {pc} += 3")
        elif op_name == 'DUP_STORE':
            _a(f"                    {stk}.append({stk}[-1]); {loc}[{u8()}] = {stk}.pop(); {pc} += 2")
        elif op_name == 'LOAD_CMP':
            _a(f"                    {v['tmp']} = {loc}[{u8()}]")
            _a(f"                    if {v['tmp']} is {v['unb']}: raise UnboundLocalError(\"cannot access local variable\")")
            _a(f"                    {stk}.append({v['tmp']}); {v['b']} = {stk}.pop(); {v['a']} = {stk}.pop(); {stk}.append({v['a']} < {v['b']}); {pc} += 2")
        elif op_name == 'NOP':
            _a(f"                    {pc} += 1")
        elif op_name == 'SETUP_EXCEPT':
            eh_var = regs.replace('_regs', '_eh')
            _a(f"                    {eh_var}.append({code}[{pc}+1] | ({code}[{pc}+2] << 8)); {pc} += 3")
        elif op_name == 'POP_EXCEPT':
            eh_var = regs.replace('_regs', '_eh')
            _a(f"                    {eh_var}.pop(); {pc} += 1")
        elif op_name == 'RERAISE':
            _a(f"                    raise {stk}.pop()")
        elif op_name == 'MORPH':
            _a(f"                    {v['tmp']} = {code}[{pc}+1] | ({code}[{pc}+2] << 8); {code}[{v['tmp']}] ^= {code}[{pc}+3]{morph_xor}; {pc} += 4")
        else:
            _a(f"                    {pc} += 1")
