import ast
import struct
import random

# opcode definitions
OP = {
    'PUSH_CONST': 0x01, 'LOAD_LOCAL': 0x02, 'STORE_LOCAL': 0x03,
    'LOAD_GLOBAL': 0x04, 'STORE_GLOBAL': 0x05,
    'DUP': 0x06, 'POP': 0x07, 'ROT2': 0x08,

    'ADD': 0x10, 'SUB': 0x11, 'MUL': 0x12, 'MOD': 0x13,
    'FLOORDIV': 0x14, 'POW': 0x15,
    'BITXOR': 0x16, 'BITAND': 0x17, 'BITOR': 0x18,
    'LSHIFT': 0x19, 'RSHIFT': 0x1A,

    'NEG': 0x20, 'INVERT': 0x21, 'BOOL_NOT': 0x22,

    'CMP_EQ': 0x30, 'CMP_NE': 0x31, 'CMP_LT': 0x32,
    'CMP_GT': 0x33, 'CMP_LE': 0x34, 'CMP_GE': 0x35,
    'CMP_IS': 0x36, 'CMP_ISNOT': 0x37, 'CMP_IN': 0x38,

    'JMP': 0x40, 'JT': 0x41, 'JF': 0x42,

    'CALL_FUNC': 0x50, 'LOAD_ATTR': 0x51, 'STORE_ATTR': 0x52,
    'CALL_METHOD': 0x53,
    'BUILD_LIST': 0x54, 'BUILD_TUPLE': 0x55,
    'SUBSCRIPT': 0x56, 'STORE_SUBSCRIPT': 0x57,
    'UNPACK': 0x58, 'BUILD_DICT': 0x59, 'BUILD_SLICE': 0x5A,

    'ITER_NEW': 0x60, 'ITER_NEXT': 0x61,

    'RET': 0x70,
    'SETUP_EXCEPT': 0x78, 'POP_EXCEPT': 0x79,
    'MORPH': 0x7A, 'RERAISE': 0x7B,

    'HALT': 0xFF,
}

#
_NO_OPERAND = {
    'ADD', 'SUB', 'MUL', 'MOD', 'FLOORDIV', 'POW',
    'BITXOR', 'BITAND', 'BITOR', 'LSHIFT', 'RSHIFT',
    'NEG', 'INVERT', 'BOOL_NOT',
    'CMP_EQ', 'CMP_NE', 'CMP_LT', 'CMP_GT', 'CMP_LE', 'CMP_GE',
    'CMP_IS', 'CMP_ISNOT', 'CMP_IN',
    'DUP', 'POP', 'ROT2', 'RET', 'HALT',
    'SUBSCRIPT', 'STORE_SUBSCRIPT', 'ITER_NEW', 'BUILD_SLICE',
    'POP_EXCEPT', 'RERAISE',
}
_U8_OPERAND = {
    'PUSH_CONST', 'LOAD_LOCAL', 'STORE_LOCAL', 'LOAD_GLOBAL', 'STORE_GLOBAL',
    'CALL_FUNC', 'LOAD_ATTR', 'STORE_ATTR',
    'BUILD_LIST', 'BUILD_TUPLE', 'UNPACK', 'BUILD_DICT',
}
_U16_OPERAND = {'JMP', 'JT', 'JF', 'ITER_NEXT', 'SETUP_EXCEPT'}
_U8U8_OPERAND = {'CALL_METHOD'}

#
_BINOP_MAP = {
    ast.Add: 'ADD', ast.Sub: 'SUB', ast.Mult: 'MUL', ast.Mod: 'MOD',
    ast.FloorDiv: 'FLOORDIV', ast.Pow: 'POW',
    ast.BitXor: 'BITXOR', ast.BitAnd: 'BITAND', ast.BitOr: 'BITOR',
    ast.LShift: 'LSHIFT', ast.RShift: 'RSHIFT',
}

_UNARYOP_MAP = {
    ast.USub: 'NEG', ast.Invert: 'INVERT', ast.Not: 'BOOL_NOT',
}

_CMPOP_MAP = {
    ast.Eq: 'CMP_EQ', ast.NotEq: 'CMP_NE', ast.Lt: 'CMP_LT',
    ast.Gt: 'CMP_GT', ast.LtE: 'CMP_LE', ast.GtE: 'CMP_GE',
    ast.Is: 'CMP_IS', ast.IsNot: 'CMP_ISNOT', ast.In: 'CMP_IN',
}


def _instr_size(op_name):
    if op_name in _NO_OPERAND:
        return 1
    if op_name in _U8_OPERAND:
        return 2
    if op_name in _U16_OPERAND:
        return 3
    if op_name in _U8U8_OPERAND:
        return 3
    return 1


_SCOPE_NODES = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda,
                ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)


def _own_nodes(body):
    stack = list(body)
    while stack:
        node = stack.pop()
        yield node
        if isinstance(node, _SCOPE_NODES):
            continue
        stack.extend(ast.iter_child_nodes(node))


def _local_bindings(body):
    globs = set()
    locals_ = set()
    for node in _own_nodes(body):
        if isinstance(node, ast.Global):
            globs.update(node.names)
        elif isinstance(node, ast.Name) and isinstance(node.ctx, (ast.Store, ast.Param)):
            locals_.add(node.id)
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            locals_.add(node.name)
        elif isinstance(node, ast.alias):
            locals_.add(node.asname or node.name.split('.')[0])
    return locals_ - globs, globs


class CompileResult:
    def __init__(self, code, constants, names, num_locals, num_args, ir=None):
        self.code = code
        self.constants = constants
        self.names = names
        self.num_locals = num_locals
        self.num_args = num_args
        self.ir = ir or []
        self.has_loop = False


class VMUnsupported(Exception):
    pass

class VMCompiler(ast.NodeVisitor):
    def __init__(self):
        self.code = []
        self.constants = []
        self.names = []
        self.locals = {}
        self.num_locals = 0
        self.num_args = 0
        self._label_counter = 0
        self._temp_counter = 0
        self._loop_stack = []
        self._globals = set()
        self.module_names = set()
        self.has_loop = False

    def _reset(self):
        self.code = []
        self.constants = []
        self.names = []
        self.locals = {}
        self.num_locals = 0
        self.num_args = 0
        self._label_counter = 0
        self._temp_counter = 0
        self._loop_stack = []
        self._globals = set()
        self.has_loop = False

    def generic_visit(self, node):
        # reject unsupported node types
        unsupported = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef,
                       ast.Lambda, ast.With, ast.Yield, ast.YieldFrom,
                       ast.AsyncFor, ast.AsyncWith, ast.Await,
                       ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp,
                       ast.Import, ast.ImportFrom, ast.Raise, ast.Assert,
                       ast.Delete, ast.NamedExpr, ast.Match, ast.Starred,
                       ast.Set)
        if isinstance(node, unsupported):
            raise VMUnsupported(type(node).__name__)
        if hasattr(ast, 'TryStar') and isinstance(node, ast.TryStar):
            raise VMUnsupported('TryStar')
        super().generic_visit(node)

    def compile_function(self, func_def, module_names=None):
        self._reset()
        self.module_names = set(module_names or ())
        if func_def.args.vararg or func_def.args.kwarg:
            raise VMUnsupported('varargs')
        if func_def.decorator_list:
            raise VMUnsupported('decorator')
        all_args = (list(func_def.args.posonlyargs) + list(func_def.args.args)
                    + list(func_def.args.kwonlyargs))
        local_names, globs = _local_bindings(func_def.body)
        self._globals = globs
        for arg in all_args:
            self.add_local(arg.arg)
        for name in sorted(local_names):
            if name not in self.locals:
                self.add_local(name)
        self.num_args = len(all_args)
        for stmt in func_def.body:
            self.visit(stmt)
        # ensure trailing RET
        if not self.code or self.code[-1][0] != 'RET':
            idx = self.add_const(None)
            self.emit('PUSH_CONST', idx)
            self.emit('RET')
        ir = list(self.code)
        result = self._resolve()
        result.ir = ir
        result.has_loop = self.has_loop
        return result

    def emit(self, op, *operands):
        self.code.append((op, *operands))

    def new_label(self):
        self._label_counter += 1
        return f'__L{self._label_counter}'

    def new_temp(self):
        self._temp_counter += 1
        return self.add_local(f'__t{self._temp_counter}')

    def place_label(self, label):
        self.code.append(('LABEL', label))

    def add_const(self, value):
        # reuse existing constant if possible
        for i, c in enumerate(self.constants):
            if c is value or (type(c) == type(value) and c == value):
                return i
        self.constants.append(value)
        return len(self.constants) - 1

    def add_name(self, name):
        if name in self.names:
            return self.names.index(name)
        self.names.append(name)
        return len(self.names) - 1

    def add_local(self, name):
        if name in self.locals:
            return self.locals[name]
        slot = self.num_locals
        self.locals[name] = slot
        self.num_locals += 1
        return slot

    #

    def visit_Constant(self, node):
        idx = self.add_const(node.value)
        self.emit('PUSH_CONST', idx)

    def visit_Global(self, node):
        self._globals.update(node.names)

    def visit_Name(self, node):
        if isinstance(node.ctx, ast.Load) and node.id in (
                'locals', 'vars', 'eval', 'exec', 'dir', 'globals',
                '_getframe', 'currentframe'):
            raise VMUnsupported('frame_access')
        if (isinstance(node.ctx, ast.Load) and node.id == 'getattr'
                and 'getattr' not in self.locals and 'getattr' not in self._globals
                and 'getattr' not in self.module_names):
            raise VMUnsupported('frame_access')
        is_global = node.id in self._globals
        if isinstance(node.ctx, ast.Store):
            if is_global:
                idx = self.add_name(node.id)
                self.emit('STORE_GLOBAL', idx)
            elif node.id in self.locals:
                self.emit('STORE_LOCAL', self.locals[node.id])
            else:
                slot = self.add_local(node.id)
                self.emit('STORE_LOCAL', slot)
        elif isinstance(node.ctx, ast.Load):
            if is_global:
                idx = self.add_name(node.id)
                self.emit('LOAD_GLOBAL', idx)
            elif node.id in self.locals:
                self.emit('LOAD_LOCAL', self.locals[node.id])
            else:
                idx = self.add_name(node.id)
                self.emit('LOAD_GLOBAL', idx)

    def visit_BinOp(self, node):
        self.visit(node.left)
        self.visit(node.right)
        op_name = _BINOP_MAP.get(type(node.op))
        if op_name is None:
            raise NotImplementedError(f'binop {type(node.op).__name__}')
        self.emit(op_name)

    def visit_UnaryOp(self, node):
        self.visit(node.operand)
        op_name = _UNARYOP_MAP.get(type(node.op))
        if op_name is None:
            raise NotImplementedError(f'unaryop {type(node.op).__name__}')
        self.emit(op_name)

    def visit_Compare(self, node):
        if len(node.ops) == 1:
            self.visit(node.left)
            self.visit(node.comparators[0])
            self.emit(_CMPOP_MAP[type(node.ops[0])])
            return
        # chained comparisons: keep the previous operand in a temp local
        end_label = self.new_label()
        self.visit(node.left)
        for i, (op, comp) in enumerate(zip(node.ops, node.comparators)):
            self.visit(comp)
            if i < len(node.ops) - 1:
                tmp = self.new_temp()
                self.emit('DUP')
                self.emit('STORE_LOCAL', tmp)
                self.emit(_CMPOP_MAP[type(op)])
                self.emit('DUP')
                self.emit('JF', end_label)
                self.emit('POP')
                self.emit('LOAD_LOCAL', tmp)
            else:
                self.emit(_CMPOP_MAP[type(op)])
        self.place_label(end_label)

    def visit_BoolOp(self, node):
        end_label = self.new_label()
        for i, val in enumerate(node.values):
            self.visit(val)
            if i < len(node.values) - 1:
                self.emit('DUP')
                if isinstance(node.op, ast.And):
                    self.emit('JF', end_label)
                else:
                    self.emit('JT', end_label)
                self.emit('POP')
        self.place_label(end_label)

    def visit_Call(self, node):
        if node.keywords or any(isinstance(arg, ast.Starred) for arg in node.args):
            raise VMUnsupported('call_keywords')
        if isinstance(node.func, ast.Name):
            name = node.func.id
        elif isinstance(node.func, ast.Attribute):
            name = node.func.attr
        else:
            name = None
        if name in ('locals', 'vars', 'eval', 'exec', 'compile', '__import__',
                    'dir', '_getframe', 'currentframe'):
            raise VMUnsupported('frame_access')
        if name == 'getattr' and isinstance(node.func, ast.Name) \
                and 'getattr' not in self.locals and 'getattr' not in self._globals \
                and 'getattr' not in self.module_names:
            if len(node.args) < 2:
                raise VMUnsupported('getattr_args')
            if not isinstance(node.args[1], ast.Constant):
                raise VMUnsupported('indirect_getattr')
            if node.args[1].value in ('locals', 'vars', 'eval', 'exec', 'dir',
                                      'globals'):
                raise VMUnsupported('frame_access')
            # constant attribute access is safe and keeps the VM path
            self.emit('LOAD_GLOBAL', self.add_name('getattr'))
            for arg in node.args:
                self.visit(arg)
            self.emit('CALL_FUNC', len(node.args))
            return
        if isinstance(node.func, ast.Attribute):
            # evaluate the attribute before the arguments, like CPython
            self.visit(node.func.value)
            self.emit('LOAD_ATTR', self.add_name(node.func.attr))
            for arg in node.args:
                self.visit(arg)
            self.emit('CALL_FUNC', len(node.args))
        else:
            self.visit(node.func)
            for arg in node.args:
                self.visit(arg)
            self.emit('CALL_FUNC', len(node.args))

    def visit_Attribute(self, node):
        if isinstance(node.ctx, ast.Load):
            self.visit(node.value)
            idx = self.add_name(node.attr)
            self.emit('LOAD_ATTR', idx)
        elif isinstance(node.ctx, ast.Store):
            idx = self.add_name(node.attr)
            self.emit('ROT2')
            self.emit('STORE_ATTR', idx)

    def visit_Subscript(self, node):
        if isinstance(node.ctx, ast.Load):
            self.visit(node.value)
            if isinstance(node.slice, ast.Slice):
                self._compile_slice(node.slice)
            else:
                self.visit(node.slice)
            self.emit('SUBSCRIPT')
        elif isinstance(node.ctx, ast.Store):
            # store_subscript expects: val obj idx on stack
            # caller should have pushed val already
            self.visit(node.value)
            if isinstance(node.slice, ast.Slice):
                self._compile_slice(node.slice)
            else:
                self.visit(node.slice)
            self.emit('STORE_SUBSCRIPT')

    def _compile_slice(self, node):
        if node.step:
            raise VMUnsupported('slice_step')
        if node.lower:
            self.visit(node.lower)
        else:
            self.emit('PUSH_CONST', self.add_const(None))
        if node.upper:
            self.visit(node.upper)
        else:
            self.emit('PUSH_CONST', self.add_const(None))
        self.emit('BUILD_SLICE')

    def visit_List(self, node):
        for elt in node.elts:
            self.visit(elt)
        self.emit('BUILD_LIST', len(node.elts))

    def visit_Tuple(self, node):
        if isinstance(node.ctx, ast.Load):
            for elt in node.elts:
                self.visit(elt)
            self.emit('BUILD_TUPLE', len(node.elts))

    def visit_Dict(self, node):
        if any(k is None for k in node.keys):
            raise VMUnsupported('dict_unpack')
        for k, v in zip(node.keys, node.values):
            self.visit(k)
            self.visit(v)
        self.emit('BUILD_DICT', len(node.keys))

    def visit_IfExp(self, node):
        else_label = self.new_label()
        end_label = self.new_label()
        self.visit(node.test)
        self.emit('JF', else_label)
        self.visit(node.body)
        self.emit('JMP', end_label)
        self.place_label(else_label)
        self.visit(node.orelse)
        self.place_label(end_label)

    def visit_JoinedStr(self, node):
        # str() is not format(x, ''); keep f-string formatting in the JIT path
        raise VMUnsupported('fstring')

    #

    def visit_Assign(self, node):
        if isinstance(node.value, ast.Name) and node.value.id in (
                'locals', 'vars', 'eval', 'exec', 'dir', 'globals',
                '_getframe', 'currentframe'):
            raise VMUnsupported('frame_access')
        self.visit(node.value)
        for i, target in enumerate(node.targets):
            if i < len(node.targets) - 1:
                self.emit('DUP')
            self._store_target(target)

    def visit_AnnAssign(self, node):
        if node.value is None:
            return
        self.visit(node.value)
        self._store_target(node.target)

    def _store_target(self, target):
        if isinstance(target, (ast.Tuple, ast.List)):
            self.emit('UNPACK', len(target.elts))
            for elt in target.elts:
                self._store_target(elt)
        elif isinstance(target, ast.Name):
            if target.id in self._globals:
                idx = self.add_name(target.id)
                self.emit('STORE_GLOBAL', idx)
            elif target.id in self.locals:
                self.emit('STORE_LOCAL', self.locals[target.id])
            else:
                slot = self.add_local(target.id)
                self.emit('STORE_LOCAL', slot)
        elif isinstance(target, ast.Subscript):
            self.visit(target.value)
            if isinstance(target.slice, ast.Slice):
                self._compile_slice(target.slice)
            else:
                self.visit(target.slice)
            self.emit('STORE_SUBSCRIPT')
        elif isinstance(target, ast.Attribute):
            self.visit(target.value)
            self.emit('ROT2')
            idx = self.add_name(target.attr)
            self.emit('STORE_ATTR', idx)
        else:
            raise VMUnsupported(f'target_{type(target).__name__}')

    def visit_AugAssign(self, node):
        # load current value
        if isinstance(node.target, ast.Name):
            name = node.target.id
            is_global = name in self._globals
            if is_global:
                idx = self.add_name(name)
                self.emit('LOAD_GLOBAL', idx)
            elif name in self.locals:
                self.emit('LOAD_LOCAL', self.locals[name])
            else:
                self.add_local(name)
                self.emit('LOAD_LOCAL', self.locals[name])
        elif isinstance(node.target, ast.Subscript):
            obj_tmp = self.new_temp()
            idx_tmp = self.new_temp()
            self.visit(node.target.value)
            self.emit('DUP')
            self.emit('STORE_LOCAL', obj_tmp)
            if isinstance(node.target.slice, ast.Slice):
                self._compile_slice(node.target.slice)
            else:
                self.visit(node.target.slice)
            self.emit('DUP')
            self.emit('STORE_LOCAL', idx_tmp)
            self.emit('SUBSCRIPT')
        elif isinstance(node.target, ast.Attribute):
            self.visit(node.target.value)
            self.emit('DUP')
            idx = self.add_name(node.target.attr)
            self.emit('LOAD_ATTR', idx)
        else:
            raise VMUnsupported('augassign_target')
        # compile rhs
        self.visit(node.value)
        # emit operation
        op_name = _BINOP_MAP.get(type(node.op))
        if op_name is None:
            raise NotImplementedError(f'augassign op {type(node.op).__name__}')
        self.emit(op_name)
        # store
        if isinstance(node.target, ast.Name):
            name = node.target.id
            if name in self._globals:
                idx = self.add_name(name)
                self.emit('STORE_GLOBAL', idx)
            else:
                self.emit('STORE_LOCAL', self.locals[name])
        elif isinstance(node.target, ast.Subscript):
            self.emit('LOAD_LOCAL', obj_tmp)
            self.emit('LOAD_LOCAL', idx_tmp)
            self.emit('STORE_SUBSCRIPT')
        elif isinstance(node.target, ast.Attribute):
            idx = self.add_name(node.target.attr)
            self.emit('STORE_ATTR', idx)

    def visit_Return(self, node):
        if node.value:
            self.visit(node.value)
        else:
            self.emit('PUSH_CONST', self.add_const(None))
        self.emit('RET')

    def _load_exc_type(self, node):
        if isinstance(node, ast.Tuple):
            for elt in node.elts:
                self._load_exc_type(elt)
            self.emit('BUILD_TUPLE', len(node.elts))
        elif isinstance(node, ast.Name):
            self.emit('LOAD_GLOBAL', self.add_name(node.id))
        elif isinstance(node, ast.Attribute):
            self.visit(node)
        else:
            raise VMUnsupported('except_type')

    def visit_Try(self, node):
        # exception-stack bookkeeping is JIT-only; never emit partial VM IR
        raise VMUnsupported('try')

    def visit_If(self, node):
        else_label = self.new_label()
        end_label = self.new_label()
        self.visit(node.test)
        self.emit('JF', else_label)
        for stmt in node.body:
            self.visit(stmt)
        if node.orelse:
            self.emit('JMP', end_label)
        self.place_label(else_label)
        if node.orelse:
            for stmt in node.orelse:
                self.visit(stmt)
        self.place_label(end_label)

    def visit_While(self, node):
        self.has_loop = True
        loop_label = self.new_label()
        else_label = self.new_label()
        end_label = self.new_label()
        self._loop_stack.append((end_label, loop_label, False))
        self.place_label(loop_label)
        self.visit(node.test)
        self.emit('JF', else_label)
        for stmt in node.body:
            self.visit(stmt)
        self.emit('JMP', loop_label)
        self.place_label(else_label)
        for stmt in node.orelse:
            self.visit(stmt)
        self.place_label(end_label)
        self._loop_stack.pop()

    def visit_For(self, node):
        self.has_loop = True
        check_label = self.new_label()
        else_label = self.new_label()
        end_label = self.new_label()
        self._loop_stack.append((end_label, check_label, True))
        self.visit(node.iter)
        self.emit('ITER_NEW')
        self.place_label(check_label)
        self.emit('ITER_NEXT', else_label)
        # store loop variable
        self._store_target(node.target)
        for stmt in node.body:
            self.visit(stmt)
        self.emit('JMP', check_label)
        self.place_label(else_label)
        for stmt in node.orelse:
            self.visit(stmt)
        self.place_label(end_label)
        self._loop_stack.pop()

    def visit_Break(self, node):
        if not self._loop_stack:
            raise SyntaxError('break outside loop')
        break_label, _, is_for = self._loop_stack[-1]
        if is_for:
            self.emit('POP')
        self.emit('JMP', break_label)

    def visit_Continue(self, node):
        if not self._loop_stack:
            raise SyntaxError('continue outside loop')
        _, cont_label, _ = self._loop_stack[-1]
        self.emit('JMP', cont_label)

    def visit_Expr(self, node):
        self.visit(node.value)
        self.emit('POP')

    def visit_Pass(self, node):
        pass

    #

    def _resolve(self):
        # first pass: compute byte offsets, collect label positions
        label_offsets = {}
        offset = 0
        for instr in self.code:
            if instr[0] == 'LABEL':
                label_offsets[instr[1]] = offset
                continue
            op_name = instr[0]
            offset += _instr_size(op_name)
        # second pass: emit bytes
        out = bytearray()
        for instr in self.code:
            if instr[0] == 'LABEL':
                continue
            op_name = instr[0]
            out.append(OP[op_name])
            if op_name in _U8_OPERAND:
                out.append(instr[1] & 0xFF)
            elif op_name in _U16_OPERAND:
                target = instr[1]
                if isinstance(target, str):
                    target = label_offsets[target]
                out.extend(struct.pack('<H', target))
            elif op_name in _U8U8_OPERAND:
                out.append(instr[1] & 0xFF)
                out.append(instr[2] & 0xFF)
        return CompileResult(
            bytes(out), self.constants, self.names,
            self.num_locals, self.num_args,
        )


if __name__ == '__main__':
    # test 1: simple arithmetic
    code1 = 'def f(a: int, b: int) -> int:\n    return a + b'
    tree = ast.parse(code1)
    compiler = VMCompiler()
    result = compiler.compile_function(tree.body[0])
    assert len(result.code) > 0
    assert result.num_args == 2
    print(f'test1: {len(result.code)} bytes, {len(result.constants)} consts')

    # test 2: if/else
    code2 = '''def f(x: int) -> int:
    if x > 0:
        return x
    else:
        return -x'''
    result2 = VMCompiler().compile_function(ast.parse(code2).body[0])
    assert len(result2.code) > 0
    print(f'test2: {len(result2.code)} bytes')

    # test 3: for loop
    code3 = '''def f(n: int) -> int:
    total = 0
    for i in range(n):
        total = total + i
    return total'''
    result3 = VMCompiler().compile_function(ast.parse(code3).body[0])
    assert len(result3.code) > 0
    print(f'test3: {len(result3.code)} bytes')

    # test 4: while + break
    code4 = '''def f(n: int) -> int:
    i = 0
    while True:
        if i >= n:
            break
        i = i + 1
    return i'''
    result4 = VMCompiler().compile_function(ast.parse(code4).body[0])
    assert len(result4.code) > 0
    print(f'test4: {len(result4.code)} bytes')

    # test 5: function call
    code5 = '''def f(a: int, b: int) -> int:
    return max(a, b)'''
    result5 = VMCompiler().compile_function(ast.parse(code5).body[0])
    assert len(result5.code) > 0
    assert 'max' in result5.names
    print(f'test5: {len(result5.code)} bytes')

    # test 6: list + subscript
    code6 = '''def f(a, b, c):
    arr = [a, b, c]
    return arr[1]'''
    result6 = VMCompiler().compile_function(ast.parse(code6).body[0])
    assert len(result6.code) > 0
    print(f'test6: {len(result6.code)} bytes')

    # test 7: tuple unpacking
    code7 = '''def f(a, b):
    a, b = b, a
    return a'''
    result7 = VMCompiler().compile_function(ast.parse(code7).body[0])
    assert len(result7.code) > 0
    print(f'test7: {len(result7.code)} bytes')

    # test 8: method call
    code8 = '''def f(s: str) -> list:
    return s.split(" ")'''
    result8 = VMCompiler().compile_function(ast.parse(code8).body[0])
    assert len(result8.code) > 0
    print(f'test8: {len(result8.code)} bytes')

    # test 9: augmented assign
    code9 = '''def f(n: int) -> int:
    x = 0
    for i in range(n):
        x += i
    return x'''
    result9 = VMCompiler().compile_function(ast.parse(code9).body[0])
    assert len(result9.code) > 0
    print(f'test9: {len(result9.code)} bytes')

    # test 10: dict
    code10 = '''def f():
    d = {"a": 1, "b": 2}
    return d["a"]'''
    result10 = VMCompiler().compile_function(ast.parse(code10).body[0])
    assert len(result10.code) > 0
    print(f'test10: {len(result10.code)} bytes')

    print('all compiler tests passed')
