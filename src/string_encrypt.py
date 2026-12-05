import ast
import random

DECRYPT_FUNC = '_sd'


class StringEncryptTransformer(ast.NodeTransformer):
    def __init__(self, helper_name=DECRYPT_FUNC):
        self.helper_name = helper_name
        self.has_strings = False
        self._in_fstring = False

    def visit_JoinedStr(self, node):
        old = self._in_fstring
        self._in_fstring = True
        self.generic_visit(node)
        self._in_fstring = old
        return node

    def _function(self, node):
        for dec in node.decorator_list:
            self.visit(dec)
        for default in list(node.args.defaults) + [d for d in node.args.kw_defaults if d]:
            self.visit(default)
        for stmt in node.body:
            self.visit(stmt)
        return node

    def visit_FunctionDef(self, node):
        return self._function(node)

    def visit_AsyncFunctionDef(self, node):
        return self._function(node)

    def visit_AnnAssign(self, node):
        self.visit(node.target)
        if node.value:
            self.visit(node.value)
        return node

    def visit_Assign(self, node):
        if (len(node.targets) == 1 and isinstance(node.targets[0], ast.Name)
                and node.targets[0].id == '__all__'):
            return node
        return self.generic_visit(node)

    def visit_Call(self, node):
        if (isinstance(node.func, ast.Name)
                and node.func.id in ('getattr', 'setattr', 'hasattr', 'delattr')
                and len(node.args) >= 2
                and isinstance(node.args[1], ast.Constant)
                and isinstance(node.args[1].value, str)):
            self.visit(node.func)
            self.visit(node.args[0])
            for arg in node.args[2:]:
                self.visit(arg)
            for keyword in node.keywords:
                self.visit(keyword.value)
            return node
        return self.generic_visit(node)

    def visit_Match(self, node):
        # pattern syntax only accepts literals; never rewrite constants there
        node.subject = self.visit(node.subject)
        for case in node.cases:
            if case.guard:
                case.guard = self.visit(case.guard)
            case.body = [self.visit(stmt) for stmt in case.body]
        return node

    def visit_Constant(self, node):
        if self._in_fstring:
            return node
        if isinstance(node.value, str) and len(node.value) > 0:
            self.has_strings = True
            return self._encrypt_string(node.value)
        if isinstance(node.value, bytes) and len(node.value) > 0:
            self.has_strings = True
            return self._encrypt_bytes(node.value)
        return node

    def _encrypt_string(self, s):
        try:
            data = s.encode('utf-8')
        except UnicodeEncodeError:
            return ast.Constant(value=s)
        key = bytes([random.randint(1, 255) for _ in range(len(data))])
        encrypted = bytes([d ^ k for d, k in zip(data, key)])
        return ast.Call(
            func=ast.Attribute(
                value=ast.Call(
                    func=ast.Name(id=self.helper_name, ctx=ast.Load()),
                    args=[ast.Constant(value=encrypted), ast.Constant(value=key)],
                    keywords=[]
                ),
                attr='decode',
                ctx=ast.Load()
            ),
            args=[ast.Constant(value='utf-8')],
            keywords=[]
        )

    def _encrypt_bytes(self, b):
        key = bytes([random.randint(1, 255) for _ in range(len(b))])
        encrypted = bytes([d ^ k for d, k in zip(b, key)])
        return ast.Call(
            func=ast.Name(id=self.helper_name, ctx=ast.Load()),
            args=[ast.Constant(value=encrypted), ast.Constant(value=key)],
            keywords=[]
        )


def get_string_decrypt_helper(helper_name=DECRYPT_FUNC, builtins_name='__builtins__'):
    code = (f"def {helper_name}(d, k):\n"
            f"    _b = {builtins_name}\n"
            f"    return _b['bytes']([a ^ b for a, b in _b['zip'](d, k)])")
    return ast.parse(code).body[0]
