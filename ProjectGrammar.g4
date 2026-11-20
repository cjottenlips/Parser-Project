/*
Command to regen parser:
antlr4 -Dlanguage=Python3 -visitor -no-listener -o generated ProjectGrammar.g4
*/

grammar ProjectGrammar;

//Entry point and general structure
program:
    NEWLINE* (statement NEWLINE+)* statement? NEWLINE* EOF;

//Types of statements
statement:
    assignment
    | conditionalStatement;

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

codeBlock:
    NEWLINE statement (NEWLINE statement)* NEWLINE
    | statement;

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
