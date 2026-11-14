/*
Command to regen parser:
antlr4 -Dlanguage=Python3 -visitor -no-listener -o generated ProjectGrammar.g4
*/

grammar ProjectGrammar;

// Entry point
program:
    NEWLINE* (statement NEWLINE+)* statement? NEWLINE* EOF;

// Statements
statement:
    assignment;

// Assignment operations
assignment:
    IDENTIFIER assignmentOperator expression;

// Assignment operators
assignmentOperator:
    ASSIGN
    | ADD_ASSIGN
    | SUBTRACT_ASSIGN
    | MULTIPLY_ASSIGN
    | DIVIDE_ASSIGN;

// Expressions
expression:
    additiveExpression;

additiveExpression:
    multiplicativeExpression ((ADD | SUBTRACT) multiplicativeExpression)*;

multiplicativeExpression:
    primaryExpression ((MULTIPLY | DIVIDE | MODULUS) primaryExpression)*;

primaryExpression:
    NUMBER
    | STRING
    | IDENTIFIER
    | BOOL
    | array
    | '(' expression ')';

array:
    '[' (expression (',' expression)*)? ']';

// Lexer rules
BOOL:
    'True'
    | 'False';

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

// Arithmetic operators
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

// Assignment operators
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
