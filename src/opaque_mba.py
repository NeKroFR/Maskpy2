import ast
import random


def _identity_wrap(expr):
    if random.random() > 0.3:
        return expr
    wrapper = random.choice([
        lambda e: ast.BinOp(left=e, op=ast.Add(), right=ast.Constant(value=0)),
        lambda e: ast.BinOp(left=e, op=ast.BitXor(), right=ast.Constant(value=0)),
        lambda e: ast.BinOp(left=e, op=ast.BitOr(), right=ast.Constant(value=0)),
        lambda e: ast.BinOp(left=e, op=ast.Mult(), right=ast.Constant(value=1)),
        lambda e: ast.BinOp(left=ast.Constant(value=0), op=ast.Add(), right=e),
        lambda e: ast.BinOp(left=ast.Constant(value=1), op=ast.Mult(), right=e),
    ])
    return wrapper(expr)


def _maybe_commute(left, op, right):
    if isinstance(op, (ast.Add, ast.Mult, ast.BitAnd, ast.BitOr, ast.BitXor)):
        if random.random() < 0.5:
            return ast.BinOp(left=right, op=op, right=left)
    return ast.BinOp(left=left, op=op, right=right)



_INT_BINOPS = (ast.Add, ast.Sub, ast.Mult, ast.Mod, ast.FloorDiv,
               ast.BitXor, ast.BitAnd, ast.BitOr, ast.LShift, ast.RShift)


class MBATransformer(ast.NodeTransformer):
    def __init__(self, param_names, param_types, known_int_vars=None, budget=400):
        self.param_names = [n for n in param_names if param_types.get(n) == 'int']
        self.param_types = param_types
        self.known_int_vars = known_int_vars or set()
        self.budget = budget

    def is_integer_expr(self, node, depth=0):
        if depth > 15 or getattr(node, '_mba_generated', False):
            return False
        if isinstance(node, ast.Name):
            # annotations are not enforced; never assume a name is an int
            return False
        if isinstance(node, ast.Constant) and isinstance(node.value, int) and not isinstance(node.value, bool):
            return True
        if isinstance(node, ast.BinOp):
            return (isinstance(node.op, _INT_BINOPS)
                    and self.is_integer_expr(node.left, depth + 1)
                    and self.is_integer_expr(node.right, depth + 1))
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.Invert, ast.USub, ast.UAdd)):
            return self.is_integer_expr(node.operand, depth + 1)
        return False

    def _mark(self, node):
        node._mba_generated = True
        self.budget -= 1
        return node

    def visit_BinOp(self, node):
        left = self.visit(node.left)
        right = self.visit(node.right)
        is_int = (self.budget > 0
                  and self.is_integer_expr(node.left)
                  and self.is_integer_expr(node.right))

        if is_int:
            if isinstance(node.op, ast.Add):
                return self._mark(_identity_wrap(mba_add(left, right)))
            elif isinstance(node.op, ast.Sub):
                return self._mark(_identity_wrap(mba_sub(left, right)))
            elif isinstance(node.op, ast.BitXor) and random.random() < 0.5:
                return self._mark(_identity_wrap(mba_xor(left, right)))
            elif isinstance(node.op, ast.BitAnd) and random.random() < 0.5:
                return self._mark(_identity_wrap(mba_and(left, right)))
            elif isinstance(node.op, ast.BitOr) and random.random() < 0.5:
                return self._mark(_identity_wrap(mba_or(left, right)))

        return ast.BinOp(left=left, op=node.op, right=right)


def mba_add(left, right):
    transforms = [
        # (a ^ b) + 2 * (a & b)
        lambda l, r: _maybe_commute(
            ast.BinOp(left=l, op=ast.BitXor(), right=r),
            ast.Add(),
            ast.BinOp(left=ast.Constant(value=2), op=ast.Mult(),
                       right=ast.BinOp(left=l, op=ast.BitAnd(), right=r))),
        # (a - ~b) - 1
        lambda l, r: ast.BinOp(
            left=ast.BinOp(left=l, op=ast.Sub(),
                            right=ast.UnaryOp(op=ast.Invert(), operand=r)),
            op=ast.Sub(), right=ast.Constant(value=1)),
        # (a | b) + (a & b)
        lambda l, r: _maybe_commute(
            ast.BinOp(left=l, op=ast.BitOr(), right=r),
            ast.Add(),
            ast.BinOp(left=l, op=ast.BitAnd(), right=r)),
        # 2 * (a | b) - (a ^ b)
        lambda l, r: ast.BinOp(
            left=ast.BinOp(
                left=ast.Constant(value=2), op=ast.Mult(),
                right=ast.BinOp(left=l, op=ast.BitOr(), right=r)),
            op=ast.Sub(),
            right=ast.BinOp(left=l, op=ast.BitXor(), right=r)),
    ]
    return random.choice(transforms)(left, right)


def mba_sub(left, right):
    transforms = [
        # (a ^ b) - 2 * (b & ~a)
        lambda l, r: ast.BinOp(
            left=ast.BinOp(left=l, op=ast.BitXor(), right=r),
            op=ast.Sub(),
            right=ast.BinOp(
                left=ast.Constant(value=2), op=ast.Mult(),
                right=ast.BinOp(left=r, op=ast.BitAnd(),
                                 right=ast.UnaryOp(op=ast.Invert(), operand=l)))),
        # (a + ~b) + 1
        lambda l, r: ast.BinOp(
            left=ast.BinOp(left=l, op=ast.Add(),
                            right=ast.UnaryOp(op=ast.Invert(), operand=r)),
            op=ast.Add(), right=ast.Constant(value=1)),
        # ~(~a + b)
        lambda l, r: ast.UnaryOp(
            op=ast.Invert(),
            operand=ast.BinOp(
                left=ast.UnaryOp(op=ast.Invert(), operand=l),
                op=ast.Add(), right=r)),
        # 2*(a & ~b) - (a ^ b)
        lambda l, r: ast.BinOp(
            left=ast.BinOp(
                left=ast.Constant(value=2), op=ast.Mult(),
                right=ast.BinOp(left=l, op=ast.BitAnd(),
                                 right=ast.UnaryOp(op=ast.Invert(), operand=r))),
            op=ast.Sub(),
            right=ast.BinOp(left=l, op=ast.BitXor(), right=r)),
        # ((a - b) + (a | b)) - (a | b)
        lambda l, r: ast.BinOp(
            left=ast.BinOp(
                left=ast.BinOp(left=l, op=ast.Sub(), right=r),
                op=ast.Add(),
                right=ast.BinOp(left=l, op=ast.BitOr(), right=r)),
            op=ast.Sub(),
            right=ast.BinOp(left=l, op=ast.BitOr(), right=r)),
    ]
    return random.choice(transforms)(left, right)


def mba_xor(left, right):
    transforms = [
        # (a | b) - (a & b)
        lambda l, r: ast.BinOp(
            left=ast.BinOp(left=l, op=ast.BitOr(), right=r),
            op=ast.Sub(),
            right=ast.BinOp(left=l, op=ast.BitAnd(), right=r)),
        # (a & ~b) | (~a & b)
        lambda l, r: ast.BinOp(
            left=ast.BinOp(
                left=l, op=ast.BitAnd(),
                right=ast.UnaryOp(op=ast.Invert(), operand=r)),
            op=ast.BitOr(),
            right=ast.BinOp(
                left=ast.UnaryOp(op=ast.Invert(), operand=l),
                op=ast.BitAnd(), right=r)),
        # (a | b) & ~(a & b)
        lambda l, r: ast.BinOp(
            left=ast.BinOp(left=l, op=ast.BitOr(), right=r),
            op=ast.BitAnd(),
            right=ast.UnaryOp(
                op=ast.Invert(),
                operand=ast.BinOp(left=l, op=ast.BitAnd(), right=r))),
    ]
    return random.choice(transforms)(left, right)


def mba_and(left, right):
    transforms = [
        # ~(~a | ~b) — De Morgan
        lambda l, r: ast.UnaryOp(
            op=ast.Invert(),
            operand=ast.BinOp(
                left=ast.UnaryOp(op=ast.Invert(), operand=l),
                op=ast.BitOr(),
                right=ast.UnaryOp(op=ast.Invert(), operand=r))),
        # (a | b) - (a ^ b)
        lambda l, r: ast.BinOp(
            left=ast.BinOp(left=l, op=ast.BitOr(), right=r),
            op=ast.Sub(),
            right=ast.BinOp(left=l, op=ast.BitXor(), right=r)),
    ]
    return random.choice(transforms)(left, right)


def mba_or(left, right):
    transforms = [
        # ~(~a & ~b) — De Morgan
        lambda l, r: ast.UnaryOp(
            op=ast.Invert(),
            operand=ast.BinOp(
                left=ast.UnaryOp(op=ast.Invert(), operand=l),
                op=ast.BitAnd(),
                right=ast.UnaryOp(op=ast.Invert(), operand=r))),
        # (a ^ b) + (a & b)
        lambda l, r: _maybe_commute(
            ast.BinOp(left=l, op=ast.BitXor(), right=r),
            ast.Add(),
            ast.BinOp(left=l, op=ast.BitAnd(), right=r)),
        # (a ^ b) | (a & b)
        lambda l, r: ast.BinOp(
            left=ast.BinOp(left=l, op=ast.BitXor(), right=r),
            op=ast.BitOr(),
            right=ast.BinOp(left=l, op=ast.BitAnd(), right=r)),
    ]
    return random.choice(transforms)(left, right)
