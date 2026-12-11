/*
Command to regen parser:
antlr4 -Dlanguage=Python3 -visitor -no-listener -o generated ProjectGrammar.g4
*/

grammar ProjectGrammar;

@lexer::header
{
from antlr4.Token import CommonToken
from antlr4 import Token
}

//Indentation tokens
tokens
{
    INDENT,
    DEDENT
}

//Helper code to track indentation level via stack
@lexer::members
{
INDENT = 40
DEDENT = 41

# Initialize the indentation stack.
def initializeIndentationStack(self):
    if not hasattr(self, "indentation_stack"):
        self.indentation_stack = [0]

# Add a new indentation level.
def pushIndentation(self, indentation):
    self.initializeIndentationStack()
    self.indentation_stack.append(indentation)

# Remove the most recent indentation level.
def popIndentation(self):
    self.initializeIndentationStack()

    if len(self.indentation_stack) > 1:
        return self.indentation_stack.pop()

# Get the current indentation level.
def getCurrentIndentation(self):
    self.initializeIndentationStack()
    return self.indentation_stack[-1]

# Initialize the pending token queue.
def initializeTokenQueue(self):
    if not hasattr(self, "pending_tokens"):
        self.pending_tokens = []

# Add a token to the pending queue.
def queueToken(self, token):
    self.initializeTokenQueue()
    self.pending_tokens.append(token)

# Create a synthetic INDENT or DEDENT token.
def createIndentationToken(self, token_type):
    token = CommonToken(
        self._tokenFactorySourcePair,
        token_type,
        Token.DEFAULT_CHANNEL,
        self._input.index,
        self._input.index - 1
    )

    token.line = self.line
    token.column = 0

    return token

# Process indentation following a newline.
def handleNewline(self):
    self.initializeIndentationStack()
    self.initializeTokenQueue()

    # Get the text matched by the NEWLINE rule.
    newline_text = self.text

    # Separate the actual newline from following whitespace.
    if newline_text.startswith("\r\n"):
        newline = "\r\n"
        indentation_text = newline_text[2:]
    else:
        newline = "\n"
        indentation_text = newline_text[1:]

    # Preserve the newline token without its indentation.
    self.text = newline

    # Ignore blank lines, comment-only lines, and EOF.
    next_character = self._input.LA(1)

    if next_character in (ord("\n"), ord("\r"), ord("#"), Token.EOF):
        return

    # Ignore indentation before triple-quoted comments.
    if next_character == 39:
        if (self._input.LA(2) == 39 and self._input.LA(3) == 39):
            return

    # Calculate indentation.
    # Tabs advance to the next multiple of 8.
    indentation = 0

    for character in indentation_text:
        if character == "\t":
            indentation = ((indentation // 8) + 1) * 8
        else:
            indentation += 1

    # Compare against the current indentation level.
    current_indentation = self.getCurrentIndentation()

    # Indentation increased: push and generate INDENT.
    if indentation > current_indentation:
        self.pushIndentation(indentation)

        self.queueToken(
            self.createIndentationToken(self.INDENT)
        )

    # Indentation decreased: pop and generate DEDENT.
    elif indentation < current_indentation:

        while indentation < current_indentation:
            self.popIndentation()

            self.queueToken(
                self.createIndentationToken(self.DEDENT)
            )

            current_indentation = self.getCurrentIndentation()

        # Reject indentation that does not match an earlier level.
        if indentation != current_indentation:
            raise ValueError("Inconsistent indentation")

# Return queued tokens before requesting another lexer token.
def nextToken(self):
    self.initializeTokenQueue()
    self.initializeIndentationStack()

    if self.pending_tokens:
        return self.pending_tokens.pop(0)

    token = super().nextToken()

    # Close any remaining indentation levels at EOF.
    if token.type == Token.EOF and len(self.indentation_stack) > 1:

        while len(self.indentation_stack) > 1:
            self.popIndentation()

            self.queueToken(
                self.createIndentationToken(self.DEDENT)
            )

        self.queueToken(token)

        return self.pending_tokens.pop(0)

    return token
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
    '\r'? '\n' [ \t]* {self.handleNewline()};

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
