import ast
import builtins
import re

counter = 1

_SKIP_SCOPES = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef,
                ast.Lambda, ast.ListComp, ast.SetComp, ast.DictComp,
                ast.GeneratorExp)


def _skip_name(name):
    return name.startswith('__') and name.endswith('__')


class CommentRemover(ast.NodeTransformer):
    def visit(self, node):
        if hasattr(node, 'body') and isinstance(node.body, list):
            node.body = [stmt for stmt in node.body if not (isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Str))]
            if not node.body and not isinstance(node, ast.Module):
                node.body = [ast.Pass()]
        return super().visit(node)


class Scope:
    def __init__(self, sid, parent, kind):
        self.sid = sid
        self.parent = parent
        self.kind = kind
        self.bindings = set()
        self.params = set()
        self.imported = set()
        self.globals = set()
        self.nonlocals = set()


class ScopeCollector(ast.NodeVisitor):
    def __init__(self, protect_annotations=False):
        self.scopes = {}
        self.stack = []
        self._next_id = 0
        self.protected = set()
        self.protect_annotations = protect_annotations
        self.dynamic_names = False
        self.has_star = False

    def new_scope(self, parent, kind):
        scope = Scope(self._next_id, parent, kind)
        self.scopes[self._next_id] = scope
        self._next_id += 1
        return scope

    def bind(self, name):
        if name and self.stack:
            self.stack[-1].bindings.add(name)

    def _annotation(self, node):
        if node is None:
            return
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            self.protected.update(re.findall(r'[A-Za-z_][A-Za-z0-9_]*', node.value))
        elif self.protect_annotations:
            for child in ast.walk(node):
                if isinstance(child, ast.Name):
                    self.protected.add(child.id)
        else:
            self.visit(node)

    def _type_params(self, node):
        for param in getattr(node, 'type_params', []) or []:
            self.visit(param)

    def _args(self, args):
        return (list(args.posonlyargs) + list(args.args) + list(args.kwonlyargs)
                + ([args.vararg] if args.vararg else [])
                + ([args.kwarg] if args.kwarg else []))

    def _own_decls(self, body):
        # collect global/nonlocal declarations that belong to this scope only
        stack = list(body)
        globs, nonlocals = set(), set()
        while stack:
            node = stack.pop()
            if isinstance(node, _SKIP_SCOPES):
                continue
            if isinstance(node, ast.Global):
                globs.update(node.names)
                continue
            if isinstance(node, ast.Nonlocal):
                nonlocals.update(node.names)
                continue
            stack.extend(ast.iter_child_nodes(node))
        return globs, nonlocals

    def _visit_function(self, node):
        self.visit(node.name and ast.Name(id=node.name, ctx=ast.Store()))
        for dec in node.decorator_list:
            self.visit(dec)
        for default in list(node.args.defaults) + [d for d in node.args.kw_defaults if d]:
            self.visit(default)
        for arg in self._args(node.args):
            self._annotation(arg.annotation)
        self._annotation(node.returns)
        self._type_params(node)
        scope = self.new_scope(self.stack[-1].sid, 'function')
        node._scope_id = scope.sid
        self.stack.append(scope)
        globs, nonlocals = self._own_decls(node.body)
        scope.globals.update(globs)
        scope.nonlocals.update(nonlocals)
        for name in globs:
            self.scopes[0].bindings.add(name)
        for arg in self._args(node.args):
            self.bind(arg.arg)
            scope.params.add(arg.arg)
        for stmt in node.body:
            self.visit(stmt)
        self.stack.pop()
        return node

    def visit_FunctionDef(self, node):
        return self._visit_function(node)

    def visit_AsyncFunctionDef(self, node):
        return self._visit_function(node)

    def visit_ClassDef(self, node):
        self.visit(ast.Name(id=node.name, ctx=ast.Store()))
        for dec in node.decorator_list:
            self.visit(dec)
        for base in node.bases:
            self.visit(base)
        for keyword in node.keywords:
            self.visit(keyword.value)
        self._type_params(node)
        scope = self.new_scope(self.stack[-1].sid, 'class')
        node._scope_id = scope.sid
        self.stack.append(scope)
        globs, nonlocals = self._own_decls(node.body)
        scope.globals.update(globs)
        scope.nonlocals.update(nonlocals)
        for name in globs:
            self.scopes[0].bindings.add(name)
        for stmt in node.body:
            self.visit(stmt)
        self.stack.pop()
        return node

    def visit_Lambda(self, node):
        for default in list(node.args.defaults) + [d for d in node.args.kw_defaults if d]:
            self.visit(default)
        scope = self.new_scope(self.stack[-1].sid, 'function')
        node._scope_id = scope.sid
        self.stack.append(scope)
        for arg in self._args(node.args):
            self.bind(arg.arg)
            scope.params.add(arg.arg)
        self.visit(node.body)
        self.stack.pop()
        return node

    def _visit_comp(self, node, parts):
        self.visit(node.generators[0].iter)
        scope = self.new_scope(self.stack[-1].sid, 'comp')
        node._scope_id = scope.sid
        self.stack.append(scope)
        for i, gen in enumerate(node.generators):
            if i:
                self.visit(gen.iter)
            self.visit(gen.target)
            for cond in gen.ifs:
                self.visit(cond)
        for part in parts:
            self.visit(part)
        self.stack.pop()
        return node

    def visit_ListComp(self, node):
        return self._visit_comp(node, [node.elt])

    def visit_SetComp(self, node):
        return self._visit_comp(node, [node.elt])

    def visit_GeneratorExp(self, node):
        return self._visit_comp(node, [node.elt])

    def visit_DictComp(self, node):
        return self._visit_comp(node, [node.key, node.value])

    def visit_Name(self, node):
        if node.id in ('locals', 'vars', 'eval', 'exec', 'dir', 'globals',
                       '_getframe', 'currentframe'):
            self.dynamic_names = True
        if isinstance(node.ctx, (ast.Store, ast.Param)):
            scope = self.stack[-1]
            if node.id not in scope.globals and node.id not in scope.nonlocals:
                self.bind(node.id)
        return node

    def visit_NamedExpr(self, node):
        # walrus inside a comprehension binds in the containing scope
        scope = self.stack[-1]
        while scope.kind == 'comp':
            scope = self.scopes[scope.parent]
        if (isinstance(node.target, ast.Name) and node.target.id not in scope.globals
                and node.target.id not in scope.nonlocals):
            scope.bindings.add(node.target.id)
        if isinstance(node.value, ast.Name) and node.value.id in (
                'locals', 'vars', 'eval', 'exec', 'dir', 'globals', 'getattr',
                '_getframe', 'currentframe'):
            self.dynamic_names = True
        self.visit(node.value)
        return node

    def visit_Assign(self, node):
        if isinstance(node.value, ast.Name) and node.value.id in (
                'locals', 'vars', 'eval', 'exec', 'dir', 'globals', 'getattr',
                '_getframe', 'currentframe'):
            self.dynamic_names = True
        self.generic_visit(node)
        return node

    def visit_AnnAssign(self, node):
        self._annotation(node.annotation)
        if node.value:
            self.visit(node.value)
        self.visit(node.target)
        return node

    def _import(self, node):
        for alias in node.names:
            if alias.name == '*':
                self.has_star = True
                continue
            name = alias.asname or alias.name.split('.')[0]
            self.bind(name)
            self.stack[-1].imported.add(name)
        return node

    def visit_Import(self, node):
        return self._import(node)

    def visit_ImportFrom(self, node):
        return self._import(node)

    def visit_Call(self, node):
        if isinstance(node.func, ast.Name):
            name = node.func.id
        elif isinstance(node.func, ast.Attribute):
            name = node.func.attr
        else:
            name = None
        if name in ('locals', 'vars', 'eval', 'exec', 'dir', 'globals',
                    '_getframe', 'currentframe'):
            self.dynamic_names = True
        if (name == 'getattr' and len(node.args) >= 2
                and (not isinstance(node.args[1], ast.Constant)
                     or node.args[1].value in ('locals', 'vars', 'eval', 'exec',
                                               'dir', 'globals'))):
            self.dynamic_names = True
        self.generic_visit(node)
        return node

    def visit_ExceptHandler(self, node):
        if node.type:
            self.visit(node.type)
        if node.name:
            self.bind(node.name)
        for stmt in node.body:
            self.visit(stmt)
        return node

    def visit_MatchAs(self, node):
        if node.name:
            self.bind(node.name)
        if node.pattern:
            self.visit(node.pattern)
        return node

    def visit_MatchStar(self, node):
        if node.name:
            self.bind(node.name)
        return node

    def visit_MatchMapping(self, node):
        for key in node.keys:
            self.visit(key)
        if node.rest:
            self.bind(node.rest)
        for pattern in node.patterns:
            self.visit(pattern)
        return node

    def visit_Module(self, node):
        scope = self.new_scope(None, 'module')
        node._scope_id = scope.sid
        self.stack.append(scope)
        for stmt in node.body:
            self.visit(stmt)
        self.stack.pop()
        return node


class RenameTransformer(ast.NodeTransformer):
    def __init__(self, scopes, tokens):
        self.scopes = scopes
        self.tokens = tokens
        self.stack = []

    def cur(self):
        return self.scopes[self.stack[-1]]

    def _nonlocal_token(self, name):
        scope = self.cur()
        parent = scope.parent
        while parent is not None:
            parent_scope = self.scopes[parent]
            if parent_scope.kind == 'function' and name in parent_scope.bindings:
                return self.tokens.get((parent, name))
            parent = parent_scope.parent
        return None

    def _resolve(self, name, store=False):
        scope = self.cur()
        if store:
            if name in scope.globals:
                return self.tokens.get((0, name))
            if name in scope.nonlocals:
                return self._nonlocal_token(name)
            return self.tokens.get((scope.sid, name))
        if name in scope.globals:
            return self.tokens.get((0, name))
        if name in scope.nonlocals:
            return self._nonlocal_token(name)
        while True:
            if name in scope.bindings:
                return self.tokens.get((scope.sid, name))
            if scope.kind == 'module':
                return None
            parent = scope.parent
            while parent is not None and self.scopes[parent].kind == 'class':
                parent = self.scopes[parent].parent
            if parent is None:
                return None
            scope = self.scopes[parent]

    def _enter(self, node):
        self.stack.append(node._scope_id)

    def _leave(self):
        self.stack.pop()

    def _visit_args_in_outer(self, args):
        for default in list(args.defaults) + [d for d in args.kw_defaults if d]:
            self.visit(default)
        for arg in (list(args.posonlyargs) + list(args.args) + list(args.kwonlyargs)
                    + ([args.vararg] if args.vararg else [])
                    + ([args.kwarg] if args.kwarg else [])):
            self._annotation_visit(arg.annotation)

    def _annotation_visit(self, node):
        if node is not None:
            self.visit(node)

    def _rename_args(self, args):
        scope_id = self.stack[-1]
        for arg in (list(args.posonlyargs) + list(args.args) + list(args.kwonlyargs)
                    + ([args.vararg] if args.vararg else [])
                    + ([args.kwarg] if args.kwarg else [])):
            token = self.tokens.get((scope_id, arg.arg))
            if token:
                arg.arg = token

    def _visit_function(self, node):
        token = self._resolve(node.name, store=True)
        if token:
            node.name = token
        for dec in node.decorator_list:
            self.visit(dec)
        self._visit_args_in_outer(node.args)
        self._annotation_visit(node.returns)
        for param in getattr(node, 'type_params', []) or []:
            self.visit(param)
        self._enter(node)
        self._rename_args(node.args)
        for stmt in node.body:
            self.visit(stmt)
        self._leave()
        return node

    def visit_FunctionDef(self, node):
        return self._visit_function(node)

    def visit_AsyncFunctionDef(self, node):
        return self._visit_function(node)

    def visit_ClassDef(self, node):
        token = self._resolve(node.name, store=True)
        if token:
            node.name = token
        for dec in node.decorator_list:
            self.visit(dec)
        for base in node.bases:
            self.visit(base)
        for keyword in node.keywords:
            self.visit(keyword.value)
        for param in getattr(node, 'type_params', []) or []:
            self.visit(param)
        self._enter(node)
        for stmt in node.body:
            self.visit(stmt)
        self._leave()
        return node

    def visit_Lambda(self, node):
        self._visit_args_in_outer(node.args)
        self._enter(node)
        self._rename_args(node.args)
        self.visit(node.body)
        self._leave()
        return node

    def _visit_comp(self, node, parts):
        self.visit(node.generators[0].iter)
        self._enter(node)
        for i, gen in enumerate(node.generators):
            if i:
                self.visit(gen.iter)
            self.visit(gen.target)
            for cond in gen.ifs:
                self.visit(cond)
        for part in parts:
            self.visit(part)
        self._leave()
        return node

    def visit_ListComp(self, node):
        return self._visit_comp(node, [node.elt])

    def visit_SetComp(self, node):
        return self._visit_comp(node, [node.elt])

    def visit_GeneratorExp(self, node):
        return self._visit_comp(node, [node.elt])

    def visit_DictComp(self, node):
        return self._visit_comp(node, [node.key, node.value])

    def visit_Name(self, node):
        token = self._resolve(node.id, store=isinstance(node.ctx, ast.Store))
        if token:
            node.id = token
        return node

    def visit_NamedExpr(self, node):
        scope = self.cur()
        while scope.kind == 'comp':
            scope = self.scopes[scope.parent]
        token = self.tokens.get((scope.sid, node.target.id))
        if token:
            node.target.id = token
        self.visit(node.value)
        return node

    def visit_Global(self, node):
        node.names = [self.tokens.get((0, name), name) for name in node.names]
        return node

    def visit_Nonlocal(self, node):
        scope = self.cur()
        names = []
        for name in node.names:
            token = None
            parent = scope.parent
            while parent is not None:
                parent_scope = self.scopes[parent]
                if parent_scope.kind == 'function' and name in parent_scope.bindings:
                    token = self.tokens.get((parent, name))
                    break
                parent = parent_scope.parent
            names.append(token or name)
        node.names = names
        return node

    def visit_ExceptHandler(self, node):
        if node.type:
            self.visit(node.type)
        if node.name:
            token = self.tokens.get((self.stack[-1], node.name))
            if token:
                node.name = token
        for stmt in node.body:
            self.visit(stmt)
        return node

    def visit_MatchAs(self, node):
        if node.pattern:
            self.visit(node.pattern)
        if node.name:
            token = self.tokens.get((self.stack[-1], node.name))
            if token:
                node.name = token
        return node

    def visit_MatchStar(self, node):
        if node.name:
            token = self.tokens.get((self.stack[-1], node.name))
            if token:
                node.name = token
        return node

    def visit_MatchMapping(self, node):
        node.keys = [self.visit(key) for key in node.keys]
        if node.rest:
            token = self.tokens.get((self.stack[-1], node.rest))
            if token:
                node.rest = token
        node.patterns = [self.visit(pattern) for pattern in node.patterns]
        return node

    def visit_Import(self, node):
        return node

    def visit_ImportFrom(self, node):
        return node

    def visit_Module(self, node):
        self._enter(node)
        for stmt in node.body:
            self.visit(stmt)
        self._leave()
        return node


def _all_identifiers(tree):
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Name):
            names.add(node.id)
        elif isinstance(node, ast.arg):
            names.add(node.arg)
        elif isinstance(node, ast.alias):
            if node.asname:
                names.add(node.asname)
            else:
                names.add(node.name.split('.')[0])
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            names.add(node.name)
    return names


def _build_tokens(scopes, protected):
    global counter
    used = set()
    tokens = {}
    for sid in sorted(scopes):
        scope = scopes[sid]
        if scope.kind in ('class', 'module'):
            continue
        for name in sorted(scope.bindings):
            if _skip_name(name) or name in scope.params or name in scope.imported:
                continue
            if name in protected:
                continue
            if scope.kind == 'module' and name in builtins.__dict__:
                continue
            while f"X{counter}" in used:
                counter += 1
            token = f"X{counter}"
            counter += 1
            used.add(token)
            tokens[(sid, name)] = token
    return tokens


def _exported(tree):
    names = set()
    for node in tree.body:
        if (isinstance(node, ast.Assign) and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Name) and node.targets[0].id == '__all__'
                and isinstance(node.value, (ast.List, ast.Tuple))):
            for elt in node.value.elts:
                if isinstance(elt, ast.Constant) and isinstance(elt.value, str):
                    names.add(elt.value)
    return names


def strip(code, return_map=False, protect_annotations=False, no_rename=False):
    global counter
    counter = 1

    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        raise ValueError(f"Invalid Python code: {e}")

    tree = CommentRemover().visit(tree)

    collector = ScopeCollector(protect_annotations=protect_annotations)
    collector.visit(tree)
    # a class body can fall back to an enclosing binding while reading a name
    # that it also assigns; never rename those names
    for scope in collector.scopes.values():
        if scope.kind != 'class':
            continue
        parent = scope.parent
        while parent is not None:
            parent_scope = collector.scopes[parent]
            if parent_scope.kind != 'class':
                collector.protected.update(scope.bindings & parent_scope.bindings)
            parent = parent_scope.parent
    collector.protected.update(_exported(tree))
    if no_rename or collector.dynamic_names or collector.has_star:
        tokens = {}
    else:
        tokens = _build_tokens(collector.scopes, collector.protected)

    used = _all_identifiers(tree)
    for key, token in list(tokens.items()):
        if token in used:
            # extremely unlikely; drop rather than shadow an existing name
            del tokens[key]

    tree = RenameTransformer(collector.scopes, tokens).visit(tree)
    ast.fix_missing_locations(tree)
    code = ast.unparse(tree).strip()
    if return_map:
        global_map = {("global", name): token
                      for (sid, name), token in tokens.items() if sid == 0}
        return code, global_map
    return code
