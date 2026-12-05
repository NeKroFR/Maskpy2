import ast
import sys
import random
import tokenize
import warnings

from strip import strip, CommentRemover
from opaque_mba import MBATransformer
from encode_types import get_type_annotation
from string_encrypt import StringEncryptTransformer, get_string_decrypt_helper, DECRYPT_FUNC
from const_unfold import ConstantUnfolder
from bytecode_obf import encrypt_function
from vm_obf import vm_obfuscate_function

sys.setrecursionlimit(10000)


def _break_sharing(node):
    if isinstance(node, ast.AST):
        new = type(node)()
        for field, value in ast.iter_fields(node):
            if isinstance(value, list):
                setattr(new, field, [_break_sharing(item) for item in value])
            elif isinstance(value, ast.AST):
                setattr(new, field, _break_sharing(value))
            else:
                setattr(new, field, value)
        for attr in ('lineno', 'col_offset', 'end_lineno', 'end_col_offset', '_mba_generated'):
            if hasattr(node, attr):
                setattr(new, attr, getattr(node, attr))
        return new
    return node


def _identifiers(tree):
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Name):
            names.add(node.id)
        elif isinstance(node, ast.arg):
            names.add(node.arg)
        elif isinstance(node, ast.alias):
            names.add(node.asname or node.name.split('.')[0])
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            names.add(node.name)
    return names


def _module_bindings(stmts):
    names = set()
    stack = list(stmts)
    while stack:
        node = stack.pop()
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            names.add(node.name)
            continue
        if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
            names.add(node.id)
        elif isinstance(node, ast.alias):
            names.add(node.asname or node.name.split('.')[0])
        elif isinstance(node, ast.Global):
            names.update(node.names)
        stack.extend(ast.iter_child_nodes(node))
    return names


def _has_future_annotations(tree):
    for node in tree.body:
        if isinstance(node, ast.ImportFrom) and node.module == '__future__':
            if any(alias.name == 'annotations' for alias in node.names):
                return True
    return False


def _pick_helper_name(tree):
    used = _identifiers(tree)
    name = DECRYPT_FUNC
    i = 1
    while name in used:
        name = f'{DECRYPT_FUNC}{i}'
        i += 1
    return name


def obfuscate_function(fun_code, helper_name=DECRYPT_FUNC, encrypt_strings=False):
    tree = ast.parse(fun_code)
    func_def = tree.body[0]
    param_names = [arg.arg for arg in func_def.args.args]
    param_types = {arg.arg: get_type_annotation(arg.annotation) for arg in func_def.args.args if arg.annotation}

    if encrypt_strings:
        tree = StringEncryptTransformer(helper_name).visit(tree)

    tree = MBATransformer(param_names, param_types).visit(tree)
    tree = _break_sharing(tree)
    tree = MBATransformer(param_names, param_types).visit(tree)
    tree = _break_sharing(tree)
    unfolder = ConstantUnfolder(probability=0.6)
    tree = unfolder.visit(tree)

    ast.fix_missing_locations(tree)
    return ast.unparse(tree).strip()


def _module_functions(stmts):
    for node in stmts:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            yield node
        elif isinstance(node, ast.If):
            yield from _module_functions(node.body)
            yield from _module_functions(node.orelse)
        elif isinstance(node, ast.Try):
            yield from _module_functions(node.body)
            for handler in node.handlers:
                yield from _module_functions(handler.body)
            yield from _module_functions(node.orelse)
            yield from _module_functions(node.finalbody)
        elif isinstance(node, ast.With):
            yield from _module_functions(node.body)
        elif isinstance(node, (ast.For, ast.While)):
            yield from _module_functions(node.body)
            yield from _module_functions(node.orelse)


def _rewrite_module(stmts, fn, names=None):
    out = []
    for node in stmts:
        if (isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
                and (names is None or node.name in names)):
            replaced = fn(node)
            if replaced is not None:
                out.extend(replaced)
                continue
        if isinstance(node, ast.If):
            node.body = _rewrite_module(node.body, fn, names)
            node.orelse = _rewrite_module(node.orelse, fn, names)
        elif isinstance(node, ast.Try):
            node.body = _rewrite_module(node.body, fn, names)
            for handler in node.handlers:
                handler.body = _rewrite_module(handler.body, fn, names)
            node.orelse = _rewrite_module(node.orelse, fn, names)
            node.finalbody = _rewrite_module(node.finalbody, fn, names)
        elif isinstance(node, ast.With):
            node.body = _rewrite_module(node.body, fn, names)
        elif isinstance(node, (ast.For, ast.While)):
            node.body = _rewrite_module(node.body, fn, names)
            node.orelse = _rewrite_module(node.orelse, fn, names)
        out.append(node)
    return out


def _encrypt_one(node, vm_count, builtins_name=None, used_vm=None, module_names=None):
    func_src = ast.unparse(node)
    if isinstance(node, ast.AsyncFunctionDef):
        # the VM cannot represent coroutines; JIT keeps async semantics
        try:
            jitted = encrypt_function(func_src, node.name, builtins_name)
            if jitted != func_src:
                return ast.parse(jitted).body
        except SyntaxError:
            pass
        warnings.warn(f"{node.name}: JIT encryption failed, keeping source", RuntimeWarning)
        return None
    try:
        vm_src = vm_obfuscate_function(func_src, node.name, vm_count=vm_count,
                                       builtins_name=builtins_name,
                                       module_names=module_names)
        if vm_src:
            if used_vm is not None:
                used_vm.append(True)
            return ast.parse(vm_src).body
    except Exception:
        pass
    try:
        jitted = encrypt_function(func_src, node.name, builtins_name)
        if jitted != func_src:
            return ast.parse(jitted).body
    except SyntaxError:
        pass
    warnings.warn(f"{node.name}: JIT encryption failed, keeping source", RuntimeWarning)
    return None


def _encrypt_all_functions(source, encrypt_names, vm_count=0, builtins_name=None,
                           module_names=None):
    tree = ast.parse(source)
    used_vm = []
    tree.body = _rewrite_module(
        tree.body,
        lambda node: _encrypt_one(node, vm_count, builtins_name, used_vm, module_names),
        encrypt_names)
    return ast.unparse(tree), bool(used_vm)


def _insert_helper(tree, helper):
    pos = 0
    if tree.body and isinstance(tree.body[0], ast.Expr) and isinstance(tree.body[0].value, ast.Constant) \
            and isinstance(tree.body[0].value.value, str):
        pos = 1
    while pos < len(tree.body):
        node = tree.body[pos]
        if isinstance(node, ast.ImportFrom) and node.module == '__future__':
            pos += 1
            continue
        break
    tree.body.insert(pos, helper)


def _builtins_name(tree):
    used = _identifiers(tree)
    i = 0
    while f'__b{i}__' in used:
        i += 1
    return f'__b{i}__'


def _has_indirect_dynamic(tree):
    for node in ast.walk(tree):
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                and node.func.id == 'getattr' and len(node.args) >= 2):
            if not isinstance(node.args[1], ast.Constant):
                return True
            if node.args[1].value in ('locals', 'vars', 'eval', 'exec',
                                      'dir', 'globals'):
                return True
    return False


def _insert_builtins_capture(tree, name):
    capture = ast.parse(
        f"{name} = __builtins__.__dict__ if hasattr(__builtins__, '__dict__') "
        f"else __builtins__").body[0]
    _insert_helper(tree, capture)


def _insert_recursion_bump(source, builtins_name):
    tree = ast.parse(source)
    stmt = ast.parse(
        f"{builtins_name}['__import__']('sys').setrecursionlimit("
        f"{builtins_name}['max']({builtins_name}['__import__']('sys').getrecursionlimit(), 4000))").body[0]
    for i, node in enumerate(tree.body):
        if (isinstance(node, ast.Assign) and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Name)
                and node.targets[0].id == builtins_name):
            tree.body.insert(i + 1, stmt)
            break
    return ast.unparse(tree)


def obfuscate(filename, functions_to_obfuscate=[], vm_count=0, seed=None):
    if seed is not None:
        random.seed(seed)

    with tokenize.open(filename) as f:
        code = f.read()

    shebang = ''
    if code.startswith('#!'):
        shebang = code.splitlines()[0] + '\n'

    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        raise ValueError(f"Invalid Python code: {e}")

    helper_name = _pick_helper_name(tree)
    builtins_name = _builtins_name(tree)
    indirect_dynamic = _has_indirect_dynamic(tree)
    module_names = _module_bindings(tree.body)

    # strip docstrings before string encryption so they are not encrypted
    tree = CommentRemover().visit(tree)
    future_annotations = _has_future_annotations(tree)
    tree = StringEncryptTransformer(helper_name).visit(tree)
    ast.fix_missing_locations(tree)

    if not functions_to_obfuscate:
        functions_to_obfuscate = [node.name for node in _module_functions(tree.body)]

    found = []

    def transform(node):
        func_code = ast.unparse(node)
        try:
            func = obfuscate_function(func_code, helper_name, encrypt_strings=False)
        except Exception as e:
            warnings.warn(f"{node.name}: AST transforms failed ({e}), using JIT only",
                          RuntimeWarning)
            func = func_code
        found.append(node.name)
        return ast.parse(func).body

    tree.body = _rewrite_module(tree.body, transform, set(functions_to_obfuscate))

    if len(found) < len(functions_to_obfuscate):
        raise ValueError(f"Some functions were not found: {set(functions_to_obfuscate) - set(found)}")

    _insert_helper(tree, get_string_decrypt_helper(helper_name, builtins_name))
    _insert_builtins_capture(tree, builtins_name)

    code = ast.unparse(tree)
    stripped, global_map = strip(code, return_map=True,
                                 protect_annotations=future_annotations,
                                 no_rename=indirect_dynamic)

    encrypt_names = {global_map.get(("global", name), name) for name in found}
    result, used_vm = _encrypt_all_functions(stripped, encrypt_names, vm_count=vm_count,
                                             builtins_name=builtins_name,
                                             module_names=module_names)
    if used_vm:
        result = _insert_recursion_bump(result, builtins_name)
    return shebang + result
