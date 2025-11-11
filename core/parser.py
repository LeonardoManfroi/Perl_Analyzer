from sly import Parser
from core.lexer import PerlLexer

class PerlParser(Parser):
    debugfile = 'parser.out'
    tokens = PerlLexer.tokens

    precedence = (
        ('left', PLUS, MINUS),
        ('left', TIMES, DIVIDE),
    )

    def __init__(self):
        self.variables = {}

    @_('statement_list')
    def program(self, p):
        return ('program', p.statement_list)

    @_('statement_list statement')
    def statement_list(self, p):
        return p.statement_list + [p.statement]

    @_('statement')
    def statement_list(self, p):
        return [p.statement]

    @_('DOLLAR ID ASSIGN expr SEMI')
    def statement(self, p):
        self.variables[p.ID] = p.expr
        return ('assign', p.ID, p.expr)

    @_('MY DOLLAR ID ASSIGN expr SEMI')
    def statement(self, p):
        self.variables[p.ID] = p.expr
        return ('my_assign', p.ID, p.expr)

    @_('PRINT LPAREN STRING RPAREN SEMI')
    def statement(self, p):
        return ('print', p.STRING)

    @_('IF LPAREN condition RPAREN block ELSE block')
    def statement(self, p):
        return ('if_else', p.condition, p.block0, p.block1)

    @_('IF LPAREN condition RPAREN block')
    def statement(self, p):
        return ('if', p.condition, p.block)

    @_('ELSIF LPAREN condition RPAREN block')
    def statement(self, p):
        return ('elsif', p.condition, p.block)

    @_('LBRACE statement_list RBRACE')
    def block(self, p):
        return ('block', p.statement_list)

    @_('expr EQ expr', 'expr NEQ expr', 'expr GT expr', 'expr LT expr', 'expr GE expr', 'expr LE expr')
    def condition(self, p):
        return ('condition', p[1], p.expr0, p.expr1)

    @_('expr PLUS expr', 'expr MINUS expr', 'expr TIMES expr', 'expr DIVIDE expr')
    def expr(self, p):
        return ('binop', p[1], p.expr0, p.expr1)

    @_('NUMBER')
    def expr(self, p):
        return int(p.NUMBER)

    @_('STRING')
    def expr(self, p):
        return p.STRING

    @_('DOLLAR ID')
    def expr(self, p):
        if p.ID in self.variables:
            return self.variables[p.ID]
        else:
            print(f"Erro: variável ${p.ID} não declarada.")
            return 0

    def error(self, p):
        if p:
            print(f"Erro de sintaxe em '{p.value}'")
        else:
            print("Erro de sintaxe no final do arquivo.")
