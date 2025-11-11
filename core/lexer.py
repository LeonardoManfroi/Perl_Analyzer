from sly import Lexer

class PerlLexer(Lexer):
    tokens = { ID, NUMBER, STRING, EQ, NEQ, GT, LT, GE, LE, IF, ELSE, ELSIF, PRINT, MY, DOLLAR, SEMI, LBRACE, RBRACE, LPAREN, RPAREN, PLUS, MINUS, TIMES, DIVIDE, ASSIGN }
    ignore = ' \t\r\n'

    literals = { '=', '+', '-', '*', '/', ';', '(', ')', '{', '}' }

    DOLLAR = r'\$'
    ID = r'[A-Za-z_][A-Za-z0-9_]*'
    NUMBER = r'\d+'
    STRING = r'"[^"]*"'
    ASSIGN = r'='
    EQ = r'=='
    NEQ = r'!='
    GT = r'>'
    LT = r'<' 
    GE = r'>='
    LE = r'<='
    PLUS = r'\+'
    MINUS = r'-'
    TIMES = r'\*'
    DIVIDE = r'/'
    SEMI = r';'
    LPAREN = r'\('
    RPAREN = r'\)'
    LBRACE = r'\{'
    RBRACE = r'\}'

    ID['if'] = IF
    ID['else'] = ELSE
    ID['elsif'] = ELSIF
    ID['print'] = PRINT
    ID['my'] = MY

    ignore_comment = r'\#.*'

    def error(self, t):
        print(f"Linha {self.lineno}: Caractere ilegal '{t.value[0]}'")
        self.index += 1
