def read_expr(s, i = 0):
    expr = []

    while i < len(s):
        c = s[i]

        if c == '(':
            sub, i = read_expr(s, i + 1)
            expr.append(sub)
        elif c == ')':
            return expr, i
        else:
            expr.append(c)

        i += 1

    return expr, i

def one_step(expr):
    new_expr = []

    # TODO, loop through list of lists and apply rule

    return new_expr, True

def multi_step(expr):
    while True:
        expr, done = one_step(expr)

        if done: break

    return expr

expr, _ = read_expr('((((S(K))B)K)KIF)')
print(expr)
print(expr == [[[[['S', ['K']], 'B'], 'K'], 'K', 'I', 'F']])