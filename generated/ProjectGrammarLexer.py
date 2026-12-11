# Generated from ProjectGrammar.g4 by ANTLR 4.13.2
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
    from typing import TextIO
else:
    from typing.io import TextIO


from antlr4.Token import CommonToken
from antlr4 import Token


def serializedATN():
    return [
        4,0,39,260,6,-1,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,
        2,6,7,6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,
        13,7,13,2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,
        19,2,20,7,20,2,21,7,21,2,22,7,22,2,23,7,23,2,24,7,24,2,25,7,25,2,
        26,7,26,2,27,7,27,2,28,7,28,2,29,7,29,2,30,7,30,2,31,7,31,2,32,7,
        32,2,33,7,33,2,34,7,34,2,35,7,35,2,36,7,36,2,37,7,37,2,38,7,38,1,
        0,1,0,1,1,1,1,1,2,1,2,1,3,1,3,1,4,1,4,1,5,1,5,1,5,1,5,1,5,1,5,1,
        5,1,5,1,5,3,5,99,8,5,1,6,1,6,1,6,1,7,1,7,1,7,1,7,1,7,1,8,1,8,1,8,
        1,8,1,8,1,9,1,9,1,9,1,9,1,9,1,9,1,10,1,10,1,10,1,10,1,11,1,11,1,
        11,1,12,1,12,1,12,1,12,1,13,1,13,1,13,1,14,1,14,1,14,1,14,1,15,1,
        15,1,16,1,16,1,16,1,17,1,17,1,18,1,18,1,18,1,19,1,19,1,19,1,20,1,
        20,1,20,1,21,1,21,1,22,1,22,5,22,158,8,22,10,22,12,22,161,9,22,1,
        23,4,23,164,8,23,11,23,12,23,165,1,23,1,23,4,23,170,8,23,11,23,12,
        23,171,3,23,174,8,23,1,24,1,24,5,24,178,8,24,10,24,12,24,181,9,24,
        1,24,1,24,1,24,5,24,186,8,24,10,24,12,24,189,9,24,1,24,3,24,192,
        8,24,1,25,4,25,195,8,25,11,25,12,25,196,1,25,1,25,1,26,3,26,202,
        8,26,1,26,1,26,5,26,206,8,26,10,26,12,26,209,9,26,1,26,1,26,1,27,
        1,27,5,27,215,8,27,10,27,12,27,218,9,27,1,27,1,27,1,28,1,28,1,28,
        1,28,5,28,226,8,28,10,28,12,28,229,9,28,1,28,1,28,1,28,1,28,1,28,
        1,28,1,29,1,29,1,30,1,30,1,31,1,31,1,32,1,32,1,33,1,33,1,34,1,34,
        1,35,1,35,1,35,1,36,1,36,1,36,1,37,1,37,1,37,1,38,1,38,1,38,1,227,
        0,39,1,1,3,2,5,3,7,4,9,5,11,6,13,7,15,8,17,9,19,10,21,11,23,12,25,
        13,27,14,29,15,31,16,33,17,35,18,37,19,39,20,41,21,43,22,45,23,47,
        24,49,25,51,26,53,27,55,28,57,29,59,30,61,31,63,32,65,33,67,34,69,
        35,71,36,73,37,75,38,77,39,1,0,8,3,0,65,90,95,95,97,122,4,0,48,57,
        65,90,95,95,97,122,1,0,48,57,3,0,10,10,13,13,34,34,3,0,10,10,13,
        13,39,39,2,0,9,9,32,32,2,0,10,10,13,13,1,0,39,39,272,0,1,1,0,0,0,
        0,3,1,0,0,0,0,5,1,0,0,0,0,7,1,0,0,0,0,9,1,0,0,0,0,11,1,0,0,0,0,13,
        1,0,0,0,0,15,1,0,0,0,0,17,1,0,0,0,0,19,1,0,0,0,0,21,1,0,0,0,0,23,
        1,0,0,0,0,25,1,0,0,0,0,27,1,0,0,0,0,29,1,0,0,0,0,31,1,0,0,0,0,33,
        1,0,0,0,0,35,1,0,0,0,0,37,1,0,0,0,0,39,1,0,0,0,0,41,1,0,0,0,0,43,
        1,0,0,0,0,45,1,0,0,0,0,47,1,0,0,0,0,49,1,0,0,0,0,51,1,0,0,0,0,53,
        1,0,0,0,0,55,1,0,0,0,0,57,1,0,0,0,0,59,1,0,0,0,0,61,1,0,0,0,0,63,
        1,0,0,0,0,65,1,0,0,0,0,67,1,0,0,0,0,69,1,0,0,0,0,71,1,0,0,0,0,73,
        1,0,0,0,0,75,1,0,0,0,0,77,1,0,0,0,1,79,1,0,0,0,3,81,1,0,0,0,5,83,
        1,0,0,0,7,85,1,0,0,0,9,87,1,0,0,0,11,98,1,0,0,0,13,100,1,0,0,0,15,
        103,1,0,0,0,17,108,1,0,0,0,19,113,1,0,0,0,21,119,1,0,0,0,23,123,
        1,0,0,0,25,126,1,0,0,0,27,130,1,0,0,0,29,133,1,0,0,0,31,137,1,0,
        0,0,33,139,1,0,0,0,35,142,1,0,0,0,37,144,1,0,0,0,39,147,1,0,0,0,
        41,150,1,0,0,0,43,153,1,0,0,0,45,155,1,0,0,0,47,163,1,0,0,0,49,191,
        1,0,0,0,51,194,1,0,0,0,53,201,1,0,0,0,55,212,1,0,0,0,57,221,1,0,
        0,0,59,236,1,0,0,0,61,238,1,0,0,0,63,240,1,0,0,0,65,242,1,0,0,0,
        67,244,1,0,0,0,69,246,1,0,0,0,71,248,1,0,0,0,73,251,1,0,0,0,75,254,
        1,0,0,0,77,257,1,0,0,0,79,80,5,40,0,0,80,2,1,0,0,0,81,82,5,44,0,
        0,82,4,1,0,0,0,83,84,5,41,0,0,84,6,1,0,0,0,85,86,5,91,0,0,86,8,1,
        0,0,0,87,88,5,93,0,0,88,10,1,0,0,0,89,90,5,84,0,0,90,91,5,114,0,
        0,91,92,5,117,0,0,92,99,5,101,0,0,93,94,5,70,0,0,94,95,5,97,0,0,
        95,96,5,108,0,0,96,97,5,115,0,0,97,99,5,101,0,0,98,89,1,0,0,0,98,
        93,1,0,0,0,99,12,1,0,0,0,100,101,5,105,0,0,101,102,5,102,0,0,102,
        14,1,0,0,0,103,104,5,101,0,0,104,105,5,108,0,0,105,106,5,105,0,0,
        106,107,5,102,0,0,107,16,1,0,0,0,108,109,5,101,0,0,109,110,5,108,
        0,0,110,111,5,115,0,0,111,112,5,101,0,0,112,18,1,0,0,0,113,114,5,
        119,0,0,114,115,5,104,0,0,115,116,5,105,0,0,116,117,5,108,0,0,117,
        118,5,101,0,0,118,20,1,0,0,0,119,120,5,102,0,0,120,121,5,111,0,0,
        121,122,5,114,0,0,122,22,1,0,0,0,123,124,5,105,0,0,124,125,5,110,
        0,0,125,24,1,0,0,0,126,127,5,97,0,0,127,128,5,110,0,0,128,129,5,
        100,0,0,129,26,1,0,0,0,130,131,5,111,0,0,131,132,5,114,0,0,132,28,
        1,0,0,0,133,134,5,110,0,0,134,135,5,111,0,0,135,136,5,116,0,0,136,
        30,1,0,0,0,137,138,5,60,0,0,138,32,1,0,0,0,139,140,5,60,0,0,140,
        141,5,61,0,0,141,34,1,0,0,0,142,143,5,62,0,0,143,36,1,0,0,0,144,
        145,5,62,0,0,145,146,5,61,0,0,146,38,1,0,0,0,147,148,5,61,0,0,148,
        149,5,61,0,0,149,40,1,0,0,0,150,151,5,33,0,0,151,152,5,61,0,0,152,
        42,1,0,0,0,153,154,5,58,0,0,154,44,1,0,0,0,155,159,7,0,0,0,156,158,
        7,1,0,0,157,156,1,0,0,0,158,161,1,0,0,0,159,157,1,0,0,0,159,160,
        1,0,0,0,160,46,1,0,0,0,161,159,1,0,0,0,162,164,7,2,0,0,163,162,1,
        0,0,0,164,165,1,0,0,0,165,163,1,0,0,0,165,166,1,0,0,0,166,173,1,
        0,0,0,167,169,5,46,0,0,168,170,7,2,0,0,169,168,1,0,0,0,170,171,1,
        0,0,0,171,169,1,0,0,0,171,172,1,0,0,0,172,174,1,0,0,0,173,167,1,
        0,0,0,173,174,1,0,0,0,174,48,1,0,0,0,175,179,5,34,0,0,176,178,8,
        3,0,0,177,176,1,0,0,0,178,181,1,0,0,0,179,177,1,0,0,0,179,180,1,
        0,0,0,180,182,1,0,0,0,181,179,1,0,0,0,182,192,5,34,0,0,183,187,5,
        39,0,0,184,186,8,4,0,0,185,184,1,0,0,0,186,189,1,0,0,0,187,185,1,
        0,0,0,187,188,1,0,0,0,188,190,1,0,0,0,189,187,1,0,0,0,190,192,5,
        39,0,0,191,175,1,0,0,0,191,183,1,0,0,0,192,50,1,0,0,0,193,195,7,
        5,0,0,194,193,1,0,0,0,195,196,1,0,0,0,196,194,1,0,0,0,196,197,1,
        0,0,0,197,198,1,0,0,0,198,199,6,25,0,0,199,52,1,0,0,0,200,202,5,
        13,0,0,201,200,1,0,0,0,201,202,1,0,0,0,202,203,1,0,0,0,203,207,5,
        10,0,0,204,206,7,5,0,0,205,204,1,0,0,0,206,209,1,0,0,0,207,205,1,
        0,0,0,207,208,1,0,0,0,208,210,1,0,0,0,209,207,1,0,0,0,210,211,6,
        26,1,0,211,54,1,0,0,0,212,216,5,35,0,0,213,215,8,6,0,0,214,213,1,
        0,0,0,215,218,1,0,0,0,216,214,1,0,0,0,216,217,1,0,0,0,217,219,1,
        0,0,0,218,216,1,0,0,0,219,220,6,27,0,0,220,56,1,0,0,0,221,222,7,
        7,0,0,222,223,7,7,0,0,223,227,7,7,0,0,224,226,9,0,0,0,225,224,1,
        0,0,0,226,229,1,0,0,0,227,228,1,0,0,0,227,225,1,0,0,0,228,230,1,
        0,0,0,229,227,1,0,0,0,230,231,7,7,0,0,231,232,7,7,0,0,232,233,7,
        7,0,0,233,234,1,0,0,0,234,235,6,28,0,0,235,58,1,0,0,0,236,237,5,
        43,0,0,237,60,1,0,0,0,238,239,5,45,0,0,239,62,1,0,0,0,240,241,5,
        42,0,0,241,64,1,0,0,0,242,243,5,47,0,0,243,66,1,0,0,0,244,245,5,
        37,0,0,245,68,1,0,0,0,246,247,5,61,0,0,247,70,1,0,0,0,248,249,5,
        43,0,0,249,250,5,61,0,0,250,72,1,0,0,0,251,252,5,45,0,0,252,253,
        5,61,0,0,253,74,1,0,0,0,254,255,5,42,0,0,255,256,5,61,0,0,256,76,
        1,0,0,0,257,258,5,47,0,0,258,259,5,61,0,0,259,78,1,0,0,0,14,0,98,
        159,165,171,173,179,187,191,196,201,207,216,227,2,6,0,0,1,26,0
    ]

class ProjectGrammarLexer(Lexer):

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    T__0 = 1
    T__1 = 2
    T__2 = 3
    T__3 = 4
    T__4 = 5
    BOOL = 6
    IF = 7
    ELIF = 8
    ELSE = 9
    WHILE = 10
    FOR = 11
    IN = 12
    AND = 13
    OR = 14
    NOT = 15
    LESS_THAN = 16
    LESS_THAN_OR_EQUAL = 17
    GREATER_THAN = 18
    GREATER_THAN_OR_EQUAL = 19
    EQUAL = 20
    NOT_EQUAL = 21
    COLON = 22
    IDENTIFIER = 23
    NUMBER = 24
    STRING = 25
    WHITESPACE = 26
    NEWLINE = 27
    IN_LINE_COMMENT = 28
    MULTILINE_COMMENT = 29
    ADD = 30
    SUBTRACT = 31
    MULTIPLY = 32
    DIVIDE = 33
    MODULUS = 34
    ASSIGN = 35
    ADD_ASSIGN = 36
    SUBTRACT_ASSIGN = 37
    MULTIPLY_ASSIGN = 38
    DIVIDE_ASSIGN = 39

    channelNames = [ u"DEFAULT_TOKEN_CHANNEL", u"HIDDEN" ]

    modeNames = [ "DEFAULT_MODE" ]

    literalNames = [ "<INVALID>",
            "'('", "','", "')'", "'['", "']'", "'if'", "'elif'", "'else'", 
            "'while'", "'for'", "'in'", "'and'", "'or'", "'not'", "'<'", 
            "'<='", "'>'", "'>='", "'=='", "'!='", "':'", "'+'", "'-'", 
            "'*'", "'/'", "'%'", "'='", "'+='", "'-='", "'*='", "'/='" ]

    symbolicNames = [ "<INVALID>",
            "BOOL", "IF", "ELIF", "ELSE", "WHILE", "FOR", "IN", "AND", "OR", 
            "NOT", "LESS_THAN", "LESS_THAN_OR_EQUAL", "GREATER_THAN", "GREATER_THAN_OR_EQUAL", 
            "EQUAL", "NOT_EQUAL", "COLON", "IDENTIFIER", "NUMBER", "STRING", 
            "WHITESPACE", "NEWLINE", "IN_LINE_COMMENT", "MULTILINE_COMMENT", 
            "ADD", "SUBTRACT", "MULTIPLY", "DIVIDE", "MODULUS", "ASSIGN", 
            "ADD_ASSIGN", "SUBTRACT_ASSIGN", "MULTIPLY_ASSIGN", "DIVIDE_ASSIGN" ]

    ruleNames = [ "T__0", "T__1", "T__2", "T__3", "T__4", "BOOL", "IF", 
                  "ELIF", "ELSE", "WHILE", "FOR", "IN", "AND", "OR", "NOT", 
                  "LESS_THAN", "LESS_THAN_OR_EQUAL", "GREATER_THAN", "GREATER_THAN_OR_EQUAL", 
                  "EQUAL", "NOT_EQUAL", "COLON", "IDENTIFIER", "NUMBER", 
                  "STRING", "WHITESPACE", "NEWLINE", "IN_LINE_COMMENT", 
                  "MULTILINE_COMMENT", "ADD", "SUBTRACT", "MULTIPLY", "DIVIDE", 
                  "MODULUS", "ASSIGN", "ADD_ASSIGN", "SUBTRACT_ASSIGN", 
                  "MULTIPLY_ASSIGN", "DIVIDE_ASSIGN" ]

    grammarFileName = "ProjectGrammar.g4"

    def __init__(self, input=None, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = LexerATNSimulator(self, self.atn, self.decisionsToDFA, PredictionContextCache())
        self._actions = None
        self._predicates = None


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


    def action(self, localctx:RuleContext, ruleIndex:int, actionIndex:int):
        if self._actions is None:
            actions = dict()
            actions[26] = self.NEWLINE_action 
            self._actions = actions
        action = self._actions.get(ruleIndex, None)
        if action is not None:
            action(localctx, actionIndex)
        else:
            raise Exception("No registered action for:" + str(ruleIndex))


    def NEWLINE_action(self, localctx:RuleContext , actionIndex:int):
        if actionIndex == 0:
            self.handleNewline()
     


