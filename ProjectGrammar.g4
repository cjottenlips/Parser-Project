/*
Command to regen parser:
antlr4 -Dlanguage=Python3 -visitor -no-listener -o generated ProjectGrammar.g4
*/

grammar ProjectGrammar;

//Indentation tokens
tokens
{
    INDENT,
    DEDENT
}

//Helper code to track indentation level via stack
@lexer::members
{
    def initializeIndentationStack(self):
        if not hasattr(self, "indentation_stack"):
            self.indentation_stack = [0]

    def pushIndentation(self, indentation):
        self.initializeIndentationStack()
        self.indentation_stack.append(indentation)

    def popIndentation(self):
        self.initializeIndentationStack()
        if len(self.indentation_stack) > 1:
            return self.indentation_stack.pop()

    def getCurrentIndentation(self):
        self.initializeIndentationStack()
        return self.indentation_stack[-1]

    def initializeTokenQueue(self):
        if not hasattr(self, "pending_tokens"):
            self.pending_tokens = []

    def queueToken(self, token):
        self.initializeTokenQueue()
        self.pending_tokens.append(token)

    def nextToken(self):
        self.initializeTokenQueue()

        if self.pending_tokens:
            return self.pending_tokens.pop(0)

        return super().nextToken()
}

//Entry point and general structure
program:
    NEWLINE* (statement NEWLINE+)* statement? NEWLINE* EOF;

//Types of statements
statement:
    assignment
    | conditionalStatement
    | loopStatement;

//Assignment operation structure
assignment:
    IDENTIFIER assignmentOperator expression;

//Assignment operators
assignmentOperator:
    ASSIGN
    | ADD_ASSIGN
    | SUBTRACT_ASSIGN
    | MULTIPLY_ASSIGN
    | DIVIDE_ASSIGN;

//Conditional statement structure
conditionalStatement:
    IF expression COLON codeBlock?
    (ELIF expression COLON codeBlock?)*
    (ELSE COLON codeBlock?)?;

loopStatement:
    whileStatement
    | forStatement;

//While structure
whileStatement:
    WHILE expression COLON codeBlock;

//For structure
forStatement:
    FOR IDENTIFIER IN expression COLON codeBlock;

codeBlock:
    NEWLINE statement (NEWLINE statement)* NEWLINE
    | statement;

functionCall:
    IDENTIFIER '(' (expression (',' expression)*)? ')';

//Expressions (or* -> and* -> not* -> comparison* -> addition/subtraction* -> multiplication/division* -> "()"*)
expression:
    orExpression;

orExpression:
    andExpression (OR andExpression)*;

andExpression:
    notExpression (AND notExpression)*;

notExpression:
    NOT notExpression
    | comparisonExpression;

comparisonExpression:
    additiveExpression ((
        LESS_THAN | LESS_THAN_OR_EQUAL | GREATER_THAN | GREATER_THAN_OR_EQUAL | EQUAL | NOT_EQUAL
        ) additiveExpression)*;

additiveExpression:
    multiplicativeExpression ((ADD | SUBTRACT) multiplicativeExpression)*;

multiplicativeExpression:
    primaryExpression ((MULTIPLY | DIVIDE | MODULUS) primaryExpression)*;

primaryExpression:
    NUMBER
    | STRING
    | IDENTIFIER
    | BOOL
    | negative
    | array
    | functionCall
    | '(' expression ')';

negative:
    SUBTRACT NUMBER
    | SUBTRACT '(' expression ')'
    | SUBTRACT IDENTIFIER;

array:
    '[' (expression (',' expression)*)? ']';

//Conditional keywords
BOOL:
    'True'
    | 'False';

IF:
    'if';

ELIF:
    'elif';

ELSE:
    'else';

//Looping keywords
WHILE:
    'while';

FOR:
    'for';

IN:
    'in';

//Logical operators
AND:
    'and';

OR:
    'or';

NOT:
    'not';

//Comparison operators
LESS_THAN:
    '<';

LESS_THAN_OR_EQUAL:
    '<=';

GREATER_THAN:
    '>';

GREATER_THAN_OR_EQUAL:
    '>=';

EQUAL:
    '==';

NOT_EQUAL:
    '!=';

COLON:
    ':';

//Primary lexer tokens
IDENTIFIER:
    [a-zA-Z_] [a-zA-Z_0-9]*;

NUMBER:
    [0-9]+ ('.' [0-9]+)?;

STRING:
    '"' ~["\r\n]* '"'
    | '\'' ~['\r\n]* '\'';

WHITESPACE:
    [ \t]+ -> skip;

NEWLINE:
    '\r'? '\n';

IN_LINE_COMMENT:
    '#' ~[\r\n]* -> skip;

MULTILINE_COMMENT:
    ['][']['] .*? ['][']['] -> skip;

//Arithmetic operators
ADD:
    '+';

SUBTRACT:
    '-';

MULTIPLY:
    '*';

DIVIDE:
    '/';

MODULUS:
    '%';

//Assignment operators
ASSIGN:
    '=';

ADD_ASSIGN:
    '+=';

SUBTRACT_ASSIGN:
    '-=';

MULTIPLY_ASSIGN:
    '*=';

DIVIDE_ASSIGN:
    '/=';
