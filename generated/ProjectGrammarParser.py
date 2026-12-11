# Generated from ProjectGrammar.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,41,232,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,1,0,
        5,0,42,8,0,10,0,12,0,45,9,0,1,0,1,0,4,0,49,8,0,11,0,12,0,50,5,0,
        53,8,0,10,0,12,0,56,9,0,1,0,3,0,59,8,0,1,0,5,0,62,8,0,10,0,12,0,
        65,9,0,1,0,1,0,1,1,1,1,1,1,3,1,72,8,1,1,2,1,2,1,2,1,2,1,3,1,3,1,
        4,1,4,1,4,1,4,3,4,84,8,4,1,4,1,4,1,4,1,4,3,4,90,8,4,5,4,92,8,4,10,
        4,12,4,95,9,4,1,4,1,4,1,4,3,4,100,8,4,3,4,102,8,4,1,5,1,5,3,5,106,
        8,5,1,6,1,6,1,6,1,6,1,6,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,8,1,8,1,8,
        1,8,5,8,124,8,8,10,8,12,8,127,9,8,1,8,1,8,1,8,3,8,132,8,8,1,9,1,
        9,1,9,1,9,1,9,5,9,139,8,9,10,9,12,9,142,9,9,3,9,144,8,9,1,9,1,9,
        1,10,1,10,1,11,1,11,1,11,5,11,153,8,11,10,11,12,11,156,9,11,1,12,
        1,12,1,12,5,12,161,8,12,10,12,12,12,164,9,12,1,13,1,13,1,13,3,13,
        169,8,13,1,14,1,14,1,14,5,14,174,8,14,10,14,12,14,177,9,14,1,15,
        1,15,1,15,5,15,182,8,15,10,15,12,15,185,9,15,1,16,1,16,1,16,5,16,
        190,8,16,10,16,12,16,193,9,16,1,17,1,17,1,17,1,17,1,17,1,17,1,17,
        1,17,1,17,1,17,1,17,3,17,206,8,17,1,18,1,18,1,18,1,18,1,18,1,18,
        1,18,1,18,1,18,3,18,217,8,18,1,19,1,19,1,19,1,19,5,19,223,8,19,10,
        19,12,19,226,9,19,3,19,228,8,19,1,19,1,19,1,19,0,0,20,0,2,4,6,8,
        10,12,14,16,18,20,22,24,26,28,30,32,34,36,38,0,4,1,0,35,39,1,0,16,
        21,1,0,30,31,1,0,32,34,245,0,43,1,0,0,0,2,71,1,0,0,0,4,73,1,0,0,
        0,6,77,1,0,0,0,8,79,1,0,0,0,10,105,1,0,0,0,12,107,1,0,0,0,14,112,
        1,0,0,0,16,131,1,0,0,0,18,133,1,0,0,0,20,147,1,0,0,0,22,149,1,0,
        0,0,24,157,1,0,0,0,26,168,1,0,0,0,28,170,1,0,0,0,30,178,1,0,0,0,
        32,186,1,0,0,0,34,205,1,0,0,0,36,216,1,0,0,0,38,218,1,0,0,0,40,42,
        5,27,0,0,41,40,1,0,0,0,42,45,1,0,0,0,43,41,1,0,0,0,43,44,1,0,0,0,
        44,54,1,0,0,0,45,43,1,0,0,0,46,48,3,2,1,0,47,49,5,27,0,0,48,47,1,
        0,0,0,49,50,1,0,0,0,50,48,1,0,0,0,50,51,1,0,0,0,51,53,1,0,0,0,52,
        46,1,0,0,0,53,56,1,0,0,0,54,52,1,0,0,0,54,55,1,0,0,0,55,58,1,0,0,
        0,56,54,1,0,0,0,57,59,3,2,1,0,58,57,1,0,0,0,58,59,1,0,0,0,59,63,
        1,0,0,0,60,62,5,27,0,0,61,60,1,0,0,0,62,65,1,0,0,0,63,61,1,0,0,0,
        63,64,1,0,0,0,64,66,1,0,0,0,65,63,1,0,0,0,66,67,5,0,0,1,67,1,1,0,
        0,0,68,72,3,4,2,0,69,72,3,8,4,0,70,72,3,10,5,0,71,68,1,0,0,0,71,
        69,1,0,0,0,71,70,1,0,0,0,72,3,1,0,0,0,73,74,5,23,0,0,74,75,3,6,3,
        0,75,76,3,20,10,0,76,5,1,0,0,0,77,78,7,0,0,0,78,7,1,0,0,0,79,80,
        5,7,0,0,80,81,3,20,10,0,81,83,5,22,0,0,82,84,3,16,8,0,83,82,1,0,
        0,0,83,84,1,0,0,0,84,93,1,0,0,0,85,86,5,8,0,0,86,87,3,20,10,0,87,
        89,5,22,0,0,88,90,3,16,8,0,89,88,1,0,0,0,89,90,1,0,0,0,90,92,1,0,
        0,0,91,85,1,0,0,0,92,95,1,0,0,0,93,91,1,0,0,0,93,94,1,0,0,0,94,101,
        1,0,0,0,95,93,1,0,0,0,96,97,5,9,0,0,97,99,5,22,0,0,98,100,3,16,8,
        0,99,98,1,0,0,0,99,100,1,0,0,0,100,102,1,0,0,0,101,96,1,0,0,0,101,
        102,1,0,0,0,102,9,1,0,0,0,103,106,3,12,6,0,104,106,3,14,7,0,105,
        103,1,0,0,0,105,104,1,0,0,0,106,11,1,0,0,0,107,108,5,10,0,0,108,
        109,3,20,10,0,109,110,5,22,0,0,110,111,3,16,8,0,111,13,1,0,0,0,112,
        113,5,11,0,0,113,114,5,23,0,0,114,115,5,12,0,0,115,116,3,20,10,0,
        116,117,5,22,0,0,117,118,3,16,8,0,118,15,1,0,0,0,119,120,5,27,0,
        0,120,125,3,2,1,0,121,122,5,27,0,0,122,124,3,2,1,0,123,121,1,0,0,
        0,124,127,1,0,0,0,125,123,1,0,0,0,125,126,1,0,0,0,126,128,1,0,0,
        0,127,125,1,0,0,0,128,129,5,27,0,0,129,132,1,0,0,0,130,132,3,2,1,
        0,131,119,1,0,0,0,131,130,1,0,0,0,132,17,1,0,0,0,133,134,5,23,0,
        0,134,143,5,1,0,0,135,140,3,20,10,0,136,137,5,2,0,0,137,139,3,20,
        10,0,138,136,1,0,0,0,139,142,1,0,0,0,140,138,1,0,0,0,140,141,1,0,
        0,0,141,144,1,0,0,0,142,140,1,0,0,0,143,135,1,0,0,0,143,144,1,0,
        0,0,144,145,1,0,0,0,145,146,5,3,0,0,146,19,1,0,0,0,147,148,3,22,
        11,0,148,21,1,0,0,0,149,154,3,24,12,0,150,151,5,14,0,0,151,153,3,
        24,12,0,152,150,1,0,0,0,153,156,1,0,0,0,154,152,1,0,0,0,154,155,
        1,0,0,0,155,23,1,0,0,0,156,154,1,0,0,0,157,162,3,26,13,0,158,159,
        5,13,0,0,159,161,3,26,13,0,160,158,1,0,0,0,161,164,1,0,0,0,162,160,
        1,0,0,0,162,163,1,0,0,0,163,25,1,0,0,0,164,162,1,0,0,0,165,166,5,
        15,0,0,166,169,3,26,13,0,167,169,3,28,14,0,168,165,1,0,0,0,168,167,
        1,0,0,0,169,27,1,0,0,0,170,175,3,30,15,0,171,172,7,1,0,0,172,174,
        3,30,15,0,173,171,1,0,0,0,174,177,1,0,0,0,175,173,1,0,0,0,175,176,
        1,0,0,0,176,29,1,0,0,0,177,175,1,0,0,0,178,183,3,32,16,0,179,180,
        7,2,0,0,180,182,3,32,16,0,181,179,1,0,0,0,182,185,1,0,0,0,183,181,
        1,0,0,0,183,184,1,0,0,0,184,31,1,0,0,0,185,183,1,0,0,0,186,191,3,
        34,17,0,187,188,7,3,0,0,188,190,3,34,17,0,189,187,1,0,0,0,190,193,
        1,0,0,0,191,189,1,0,0,0,191,192,1,0,0,0,192,33,1,0,0,0,193,191,1,
        0,0,0,194,206,5,24,0,0,195,206,5,25,0,0,196,206,5,23,0,0,197,206,
        5,6,0,0,198,206,3,36,18,0,199,206,3,38,19,0,200,206,3,18,9,0,201,
        202,5,1,0,0,202,203,3,20,10,0,203,204,5,3,0,0,204,206,1,0,0,0,205,
        194,1,0,0,0,205,195,1,0,0,0,205,196,1,0,0,0,205,197,1,0,0,0,205,
        198,1,0,0,0,205,199,1,0,0,0,205,200,1,0,0,0,205,201,1,0,0,0,206,
        35,1,0,0,0,207,208,5,31,0,0,208,217,5,24,0,0,209,210,5,31,0,0,210,
        211,5,1,0,0,211,212,3,20,10,0,212,213,5,3,0,0,213,217,1,0,0,0,214,
        215,5,31,0,0,215,217,5,23,0,0,216,207,1,0,0,0,216,209,1,0,0,0,216,
        214,1,0,0,0,217,37,1,0,0,0,218,227,5,4,0,0,219,224,3,20,10,0,220,
        221,5,2,0,0,221,223,3,20,10,0,222,220,1,0,0,0,223,226,1,0,0,0,224,
        222,1,0,0,0,224,225,1,0,0,0,225,228,1,0,0,0,226,224,1,0,0,0,227,
        219,1,0,0,0,227,228,1,0,0,0,228,229,1,0,0,0,229,230,5,5,0,0,230,
        39,1,0,0,0,26,43,50,54,58,63,71,83,89,93,99,101,105,125,131,140,
        143,154,162,168,175,183,191,205,216,224,227
    ]

class ProjectGrammarParser ( Parser ):

    grammarFileName = "ProjectGrammar.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'('", "','", "')'", "'['", "']'", "<INVALID>", 
                     "'if'", "'elif'", "'else'", "'while'", "'for'", "'in'", 
                     "'and'", "'or'", "'not'", "'<'", "'<='", "'>'", "'>='", 
                     "'=='", "'!='", "':'", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "'+'", "'-'", "'*'", "'/'", "'%'", "'='", "'+='", "'-='", 
                     "'*='", "'/='" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "BOOL", "IF", "ELIF", "ELSE", 
                      "WHILE", "FOR", "IN", "AND", "OR", "NOT", "LESS_THAN", 
                      "LESS_THAN_OR_EQUAL", "GREATER_THAN", "GREATER_THAN_OR_EQUAL", 
                      "EQUAL", "NOT_EQUAL", "COLON", "IDENTIFIER", "NUMBER", 
                      "STRING", "WHITESPACE", "NEWLINE", "IN_LINE_COMMENT", 
                      "MULTILINE_COMMENT", "ADD", "SUBTRACT", "MULTIPLY", 
                      "DIVIDE", "MODULUS", "ASSIGN", "ADD_ASSIGN", "SUBTRACT_ASSIGN", 
                      "MULTIPLY_ASSIGN", "DIVIDE_ASSIGN", "INDENT", "DEDENT" ]

    RULE_program = 0
    RULE_statement = 1
    RULE_assignment = 2
    RULE_assignmentOperator = 3
    RULE_conditionalStatement = 4
    RULE_loopStatement = 5
    RULE_whileStatement = 6
    RULE_forStatement = 7
    RULE_codeBlock = 8
    RULE_functionCall = 9
    RULE_expression = 10
    RULE_orExpression = 11
    RULE_andExpression = 12
    RULE_notExpression = 13
    RULE_comparisonExpression = 14
    RULE_additiveExpression = 15
    RULE_multiplicativeExpression = 16
    RULE_primaryExpression = 17
    RULE_negative = 18
    RULE_array = 19

    ruleNames =  [ "program", "statement", "assignment", "assignmentOperator", 
                   "conditionalStatement", "loopStatement", "whileStatement", 
                   "forStatement", "codeBlock", "functionCall", "expression", 
                   "orExpression", "andExpression", "notExpression", "comparisonExpression", 
                   "additiveExpression", "multiplicativeExpression", "primaryExpression", 
                   "negative", "array" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    T__3=4
    T__4=5
    BOOL=6
    IF=7
    ELIF=8
    ELSE=9
    WHILE=10
    FOR=11
    IN=12
    AND=13
    OR=14
    NOT=15
    LESS_THAN=16
    LESS_THAN_OR_EQUAL=17
    GREATER_THAN=18
    GREATER_THAN_OR_EQUAL=19
    EQUAL=20
    NOT_EQUAL=21
    COLON=22
    IDENTIFIER=23
    NUMBER=24
    STRING=25
    WHITESPACE=26
    NEWLINE=27
    IN_LINE_COMMENT=28
    MULTILINE_COMMENT=29
    ADD=30
    SUBTRACT=31
    MULTIPLY=32
    DIVIDE=33
    MODULUS=34
    ASSIGN=35
    ADD_ASSIGN=36
    SUBTRACT_ASSIGN=37
    MULTIPLY_ASSIGN=38
    DIVIDE_ASSIGN=39
    INDENT=40
    DEDENT=41

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(ProjectGrammarParser.EOF, 0)

        def NEWLINE(self, i:int=None):
            if i is None:
                return self.getTokens(ProjectGrammarParser.NEWLINE)
            else:
                return self.getToken(ProjectGrammarParser.NEWLINE, i)

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ProjectGrammarParser.StatementContext)
            else:
                return self.getTypedRuleContext(ProjectGrammarParser.StatementContext,i)


        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_program

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProgram" ):
                return visitor.visitProgram(self)
            else:
                return visitor.visitChildren(self)




    def program(self):

        localctx = ProjectGrammarParser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 43
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,0,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 40
                    self.match(ProjectGrammarParser.NEWLINE) 
                self.state = 45
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,0,self._ctx)

            self.state = 54
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,2,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 46
                    self.statement()
                    self.state = 48 
                    self._errHandler.sync(self)
                    _alt = 1
                    while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                        if _alt == 1:
                            self.state = 47
                            self.match(ProjectGrammarParser.NEWLINE)

                        else:
                            raise NoViableAltException(self)
                        self.state = 50 
                        self._errHandler.sync(self)
                        _alt = self._interp.adaptivePredict(self._input,1,self._ctx)
             
                self.state = 56
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,2,self._ctx)

            self.state = 58
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 8391808) != 0):
                self.state = 57
                self.statement()


            self.state = 63
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==27:
                self.state = 60
                self.match(ProjectGrammarParser.NEWLINE)
                self.state = 65
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 66
            self.match(ProjectGrammarParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def assignment(self):
            return self.getTypedRuleContext(ProjectGrammarParser.AssignmentContext,0)


        def conditionalStatement(self):
            return self.getTypedRuleContext(ProjectGrammarParser.ConditionalStatementContext,0)


        def loopStatement(self):
            return self.getTypedRuleContext(ProjectGrammarParser.LoopStatementContext,0)


        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_statement

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStatement" ):
                return visitor.visitStatement(self)
            else:
                return visitor.visitChildren(self)




    def statement(self):

        localctx = ProjectGrammarParser.StatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_statement)
        try:
            self.state = 71
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [23]:
                self.enterOuterAlt(localctx, 1)
                self.state = 68
                self.assignment()
                pass
            elif token in [7]:
                self.enterOuterAlt(localctx, 2)
                self.state = 69
                self.conditionalStatement()
                pass
            elif token in [10, 11]:
                self.enterOuterAlt(localctx, 3)
                self.state = 70
                self.loopStatement()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AssignmentContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENTIFIER(self):
            return self.getToken(ProjectGrammarParser.IDENTIFIER, 0)

        def assignmentOperator(self):
            return self.getTypedRuleContext(ProjectGrammarParser.AssignmentOperatorContext,0)


        def expression(self):
            return self.getTypedRuleContext(ProjectGrammarParser.ExpressionContext,0)


        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_assignment

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAssignment" ):
                return visitor.visitAssignment(self)
            else:
                return visitor.visitChildren(self)




    def assignment(self):

        localctx = ProjectGrammarParser.AssignmentContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_assignment)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 73
            self.match(ProjectGrammarParser.IDENTIFIER)
            self.state = 74
            self.assignmentOperator()
            self.state = 75
            self.expression()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AssignmentOperatorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ASSIGN(self):
            return self.getToken(ProjectGrammarParser.ASSIGN, 0)

        def ADD_ASSIGN(self):
            return self.getToken(ProjectGrammarParser.ADD_ASSIGN, 0)

        def SUBTRACT_ASSIGN(self):
            return self.getToken(ProjectGrammarParser.SUBTRACT_ASSIGN, 0)

        def MULTIPLY_ASSIGN(self):
            return self.getToken(ProjectGrammarParser.MULTIPLY_ASSIGN, 0)

        def DIVIDE_ASSIGN(self):
            return self.getToken(ProjectGrammarParser.DIVIDE_ASSIGN, 0)

        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_assignmentOperator

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAssignmentOperator" ):
                return visitor.visitAssignmentOperator(self)
            else:
                return visitor.visitChildren(self)




    def assignmentOperator(self):

        localctx = ProjectGrammarParser.AssignmentOperatorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_assignmentOperator)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 77
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 1065151889408) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConditionalStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IF(self):
            return self.getToken(ProjectGrammarParser.IF, 0)

        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ProjectGrammarParser.ExpressionContext)
            else:
                return self.getTypedRuleContext(ProjectGrammarParser.ExpressionContext,i)


        def COLON(self, i:int=None):
            if i is None:
                return self.getTokens(ProjectGrammarParser.COLON)
            else:
                return self.getToken(ProjectGrammarParser.COLON, i)

        def codeBlock(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ProjectGrammarParser.CodeBlockContext)
            else:
                return self.getTypedRuleContext(ProjectGrammarParser.CodeBlockContext,i)


        def ELIF(self, i:int=None):
            if i is None:
                return self.getTokens(ProjectGrammarParser.ELIF)
            else:
                return self.getToken(ProjectGrammarParser.ELIF, i)

        def ELSE(self):
            return self.getToken(ProjectGrammarParser.ELSE, 0)

        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_conditionalStatement

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConditionalStatement" ):
                return visitor.visitConditionalStatement(self)
            else:
                return visitor.visitChildren(self)




    def conditionalStatement(self):

        localctx = ProjectGrammarParser.ConditionalStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_conditionalStatement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 79
            self.match(ProjectGrammarParser.IF)
            self.state = 80
            self.expression()
            self.state = 81
            self.match(ProjectGrammarParser.COLON)
            self.state = 83
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,6,self._ctx)
            if la_ == 1:
                self.state = 82
                self.codeBlock()


            self.state = 93
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,8,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 85
                    self.match(ProjectGrammarParser.ELIF)
                    self.state = 86
                    self.expression()
                    self.state = 87
                    self.match(ProjectGrammarParser.COLON)
                    self.state = 89
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,7,self._ctx)
                    if la_ == 1:
                        self.state = 88
                        self.codeBlock()

             
                self.state = 95
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,8,self._ctx)

            self.state = 101
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,10,self._ctx)
            if la_ == 1:
                self.state = 96
                self.match(ProjectGrammarParser.ELSE)
                self.state = 97
                self.match(ProjectGrammarParser.COLON)
                self.state = 99
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,9,self._ctx)
                if la_ == 1:
                    self.state = 98
                    self.codeBlock()




        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LoopStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def whileStatement(self):
            return self.getTypedRuleContext(ProjectGrammarParser.WhileStatementContext,0)


        def forStatement(self):
            return self.getTypedRuleContext(ProjectGrammarParser.ForStatementContext,0)


        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_loopStatement

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLoopStatement" ):
                return visitor.visitLoopStatement(self)
            else:
                return visitor.visitChildren(self)




    def loopStatement(self):

        localctx = ProjectGrammarParser.LoopStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_loopStatement)
        try:
            self.state = 105
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [10]:
                self.enterOuterAlt(localctx, 1)
                self.state = 103
                self.whileStatement()
                pass
            elif token in [11]:
                self.enterOuterAlt(localctx, 2)
                self.state = 104
                self.forStatement()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class WhileStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def WHILE(self):
            return self.getToken(ProjectGrammarParser.WHILE, 0)

        def expression(self):
            return self.getTypedRuleContext(ProjectGrammarParser.ExpressionContext,0)


        def COLON(self):
            return self.getToken(ProjectGrammarParser.COLON, 0)

        def codeBlock(self):
            return self.getTypedRuleContext(ProjectGrammarParser.CodeBlockContext,0)


        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_whileStatement

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitWhileStatement" ):
                return visitor.visitWhileStatement(self)
            else:
                return visitor.visitChildren(self)




    def whileStatement(self):

        localctx = ProjectGrammarParser.WhileStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_whileStatement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 107
            self.match(ProjectGrammarParser.WHILE)
            self.state = 108
            self.expression()
            self.state = 109
            self.match(ProjectGrammarParser.COLON)
            self.state = 110
            self.codeBlock()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ForStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def FOR(self):
            return self.getToken(ProjectGrammarParser.FOR, 0)

        def IDENTIFIER(self):
            return self.getToken(ProjectGrammarParser.IDENTIFIER, 0)

        def IN(self):
            return self.getToken(ProjectGrammarParser.IN, 0)

        def expression(self):
            return self.getTypedRuleContext(ProjectGrammarParser.ExpressionContext,0)


        def COLON(self):
            return self.getToken(ProjectGrammarParser.COLON, 0)

        def codeBlock(self):
            return self.getTypedRuleContext(ProjectGrammarParser.CodeBlockContext,0)


        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_forStatement

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitForStatement" ):
                return visitor.visitForStatement(self)
            else:
                return visitor.visitChildren(self)




    def forStatement(self):

        localctx = ProjectGrammarParser.ForStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_forStatement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 112
            self.match(ProjectGrammarParser.FOR)
            self.state = 113
            self.match(ProjectGrammarParser.IDENTIFIER)
            self.state = 114
            self.match(ProjectGrammarParser.IN)
            self.state = 115
            self.expression()
            self.state = 116
            self.match(ProjectGrammarParser.COLON)
            self.state = 117
            self.codeBlock()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CodeBlockContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NEWLINE(self, i:int=None):
            if i is None:
                return self.getTokens(ProjectGrammarParser.NEWLINE)
            else:
                return self.getToken(ProjectGrammarParser.NEWLINE, i)

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ProjectGrammarParser.StatementContext)
            else:
                return self.getTypedRuleContext(ProjectGrammarParser.StatementContext,i)


        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_codeBlock

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCodeBlock" ):
                return visitor.visitCodeBlock(self)
            else:
                return visitor.visitChildren(self)




    def codeBlock(self):

        localctx = ProjectGrammarParser.CodeBlockContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_codeBlock)
        try:
            self.state = 131
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [27]:
                self.enterOuterAlt(localctx, 1)
                self.state = 119
                self.match(ProjectGrammarParser.NEWLINE)
                self.state = 120
                self.statement()
                self.state = 125
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,12,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 121
                        self.match(ProjectGrammarParser.NEWLINE)
                        self.state = 122
                        self.statement() 
                    self.state = 127
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,12,self._ctx)

                self.state = 128
                self.match(ProjectGrammarParser.NEWLINE)
                pass
            elif token in [7, 10, 11, 23]:
                self.enterOuterAlt(localctx, 2)
                self.state = 130
                self.statement()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FunctionCallContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENTIFIER(self):
            return self.getToken(ProjectGrammarParser.IDENTIFIER, 0)

        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ProjectGrammarParser.ExpressionContext)
            else:
                return self.getTypedRuleContext(ProjectGrammarParser.ExpressionContext,i)


        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_functionCall

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFunctionCall" ):
                return visitor.visitFunctionCall(self)
            else:
                return visitor.visitChildren(self)




    def functionCall(self):

        localctx = ProjectGrammarParser.FunctionCallContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_functionCall)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 133
            self.match(ProjectGrammarParser.IDENTIFIER)
            self.state = 134
            self.match(ProjectGrammarParser.T__0)
            self.state = 143
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 2206236754) != 0):
                self.state = 135
                self.expression()
                self.state = 140
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==2:
                    self.state = 136
                    self.match(ProjectGrammarParser.T__1)
                    self.state = 137
                    self.expression()
                    self.state = 142
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)



            self.state = 145
            self.match(ProjectGrammarParser.T__2)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def orExpression(self):
            return self.getTypedRuleContext(ProjectGrammarParser.OrExpressionContext,0)


        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_expression

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExpression" ):
                return visitor.visitExpression(self)
            else:
                return visitor.visitChildren(self)




    def expression(self):

        localctx = ProjectGrammarParser.ExpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_expression)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 147
            self.orExpression()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class OrExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def andExpression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ProjectGrammarParser.AndExpressionContext)
            else:
                return self.getTypedRuleContext(ProjectGrammarParser.AndExpressionContext,i)


        def OR(self, i:int=None):
            if i is None:
                return self.getTokens(ProjectGrammarParser.OR)
            else:
                return self.getToken(ProjectGrammarParser.OR, i)

        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_orExpression

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOrExpression" ):
                return visitor.visitOrExpression(self)
            else:
                return visitor.visitChildren(self)




    def orExpression(self):

        localctx = ProjectGrammarParser.OrExpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_orExpression)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 149
            self.andExpression()
            self.state = 154
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==14:
                self.state = 150
                self.match(ProjectGrammarParser.OR)
                self.state = 151
                self.andExpression()
                self.state = 156
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AndExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def notExpression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ProjectGrammarParser.NotExpressionContext)
            else:
                return self.getTypedRuleContext(ProjectGrammarParser.NotExpressionContext,i)


        def AND(self, i:int=None):
            if i is None:
                return self.getTokens(ProjectGrammarParser.AND)
            else:
                return self.getToken(ProjectGrammarParser.AND, i)

        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_andExpression

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAndExpression" ):
                return visitor.visitAndExpression(self)
            else:
                return visitor.visitChildren(self)




    def andExpression(self):

        localctx = ProjectGrammarParser.AndExpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_andExpression)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 157
            self.notExpression()
            self.state = 162
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==13:
                self.state = 158
                self.match(ProjectGrammarParser.AND)
                self.state = 159
                self.notExpression()
                self.state = 164
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class NotExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NOT(self):
            return self.getToken(ProjectGrammarParser.NOT, 0)

        def notExpression(self):
            return self.getTypedRuleContext(ProjectGrammarParser.NotExpressionContext,0)


        def comparisonExpression(self):
            return self.getTypedRuleContext(ProjectGrammarParser.ComparisonExpressionContext,0)


        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_notExpression

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNotExpression" ):
                return visitor.visitNotExpression(self)
            else:
                return visitor.visitChildren(self)




    def notExpression(self):

        localctx = ProjectGrammarParser.NotExpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_notExpression)
        try:
            self.state = 168
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [15]:
                self.enterOuterAlt(localctx, 1)
                self.state = 165
                self.match(ProjectGrammarParser.NOT)
                self.state = 166
                self.notExpression()
                pass
            elif token in [1, 4, 6, 23, 24, 25, 31]:
                self.enterOuterAlt(localctx, 2)
                self.state = 167
                self.comparisonExpression()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ComparisonExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def additiveExpression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ProjectGrammarParser.AdditiveExpressionContext)
            else:
                return self.getTypedRuleContext(ProjectGrammarParser.AdditiveExpressionContext,i)


        def LESS_THAN(self, i:int=None):
            if i is None:
                return self.getTokens(ProjectGrammarParser.LESS_THAN)
            else:
                return self.getToken(ProjectGrammarParser.LESS_THAN, i)

        def LESS_THAN_OR_EQUAL(self, i:int=None):
            if i is None:
                return self.getTokens(ProjectGrammarParser.LESS_THAN_OR_EQUAL)
            else:
                return self.getToken(ProjectGrammarParser.LESS_THAN_OR_EQUAL, i)

        def GREATER_THAN(self, i:int=None):
            if i is None:
                return self.getTokens(ProjectGrammarParser.GREATER_THAN)
            else:
                return self.getToken(ProjectGrammarParser.GREATER_THAN, i)

        def GREATER_THAN_OR_EQUAL(self, i:int=None):
            if i is None:
                return self.getTokens(ProjectGrammarParser.GREATER_THAN_OR_EQUAL)
            else:
                return self.getToken(ProjectGrammarParser.GREATER_THAN_OR_EQUAL, i)

        def EQUAL(self, i:int=None):
            if i is None:
                return self.getTokens(ProjectGrammarParser.EQUAL)
            else:
                return self.getToken(ProjectGrammarParser.EQUAL, i)

        def NOT_EQUAL(self, i:int=None):
            if i is None:
                return self.getTokens(ProjectGrammarParser.NOT_EQUAL)
            else:
                return self.getToken(ProjectGrammarParser.NOT_EQUAL, i)

        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_comparisonExpression

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitComparisonExpression" ):
                return visitor.visitComparisonExpression(self)
            else:
                return visitor.visitChildren(self)




    def comparisonExpression(self):

        localctx = ProjectGrammarParser.ComparisonExpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_comparisonExpression)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 170
            self.additiveExpression()
            self.state = 175
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 4128768) != 0):
                self.state = 171
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 4128768) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 172
                self.additiveExpression()
                self.state = 177
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AdditiveExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def multiplicativeExpression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ProjectGrammarParser.MultiplicativeExpressionContext)
            else:
                return self.getTypedRuleContext(ProjectGrammarParser.MultiplicativeExpressionContext,i)


        def ADD(self, i:int=None):
            if i is None:
                return self.getTokens(ProjectGrammarParser.ADD)
            else:
                return self.getToken(ProjectGrammarParser.ADD, i)

        def SUBTRACT(self, i:int=None):
            if i is None:
                return self.getTokens(ProjectGrammarParser.SUBTRACT)
            else:
                return self.getToken(ProjectGrammarParser.SUBTRACT, i)

        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_additiveExpression

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAdditiveExpression" ):
                return visitor.visitAdditiveExpression(self)
            else:
                return visitor.visitChildren(self)




    def additiveExpression(self):

        localctx = ProjectGrammarParser.AdditiveExpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_additiveExpression)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 178
            self.multiplicativeExpression()
            self.state = 183
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==30 or _la==31:
                self.state = 179
                _la = self._input.LA(1)
                if not(_la==30 or _la==31):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 180
                self.multiplicativeExpression()
                self.state = 185
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MultiplicativeExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def primaryExpression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ProjectGrammarParser.PrimaryExpressionContext)
            else:
                return self.getTypedRuleContext(ProjectGrammarParser.PrimaryExpressionContext,i)


        def MULTIPLY(self, i:int=None):
            if i is None:
                return self.getTokens(ProjectGrammarParser.MULTIPLY)
            else:
                return self.getToken(ProjectGrammarParser.MULTIPLY, i)

        def DIVIDE(self, i:int=None):
            if i is None:
                return self.getTokens(ProjectGrammarParser.DIVIDE)
            else:
                return self.getToken(ProjectGrammarParser.DIVIDE, i)

        def MODULUS(self, i:int=None):
            if i is None:
                return self.getTokens(ProjectGrammarParser.MODULUS)
            else:
                return self.getToken(ProjectGrammarParser.MODULUS, i)

        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_multiplicativeExpression

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMultiplicativeExpression" ):
                return visitor.visitMultiplicativeExpression(self)
            else:
                return visitor.visitChildren(self)




    def multiplicativeExpression(self):

        localctx = ProjectGrammarParser.MultiplicativeExpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_multiplicativeExpression)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 186
            self.primaryExpression()
            self.state = 191
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 30064771072) != 0):
                self.state = 187
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 30064771072) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 188
                self.primaryExpression()
                self.state = 193
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PrimaryExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NUMBER(self):
            return self.getToken(ProjectGrammarParser.NUMBER, 0)

        def STRING(self):
            return self.getToken(ProjectGrammarParser.STRING, 0)

        def IDENTIFIER(self):
            return self.getToken(ProjectGrammarParser.IDENTIFIER, 0)

        def BOOL(self):
            return self.getToken(ProjectGrammarParser.BOOL, 0)

        def negative(self):
            return self.getTypedRuleContext(ProjectGrammarParser.NegativeContext,0)


        def array(self):
            return self.getTypedRuleContext(ProjectGrammarParser.ArrayContext,0)


        def functionCall(self):
            return self.getTypedRuleContext(ProjectGrammarParser.FunctionCallContext,0)


        def expression(self):
            return self.getTypedRuleContext(ProjectGrammarParser.ExpressionContext,0)


        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_primaryExpression

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrimaryExpression" ):
                return visitor.visitPrimaryExpression(self)
            else:
                return visitor.visitChildren(self)




    def primaryExpression(self):

        localctx = ProjectGrammarParser.PrimaryExpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_primaryExpression)
        try:
            self.state = 205
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,22,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 194
                self.match(ProjectGrammarParser.NUMBER)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 195
                self.match(ProjectGrammarParser.STRING)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 196
                self.match(ProjectGrammarParser.IDENTIFIER)
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 197
                self.match(ProjectGrammarParser.BOOL)
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 198
                self.negative()
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 199
                self.array()
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 200
                self.functionCall()
                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 201
                self.match(ProjectGrammarParser.T__0)
                self.state = 202
                self.expression()
                self.state = 203
                self.match(ProjectGrammarParser.T__2)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class NegativeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def SUBTRACT(self):
            return self.getToken(ProjectGrammarParser.SUBTRACT, 0)

        def NUMBER(self):
            return self.getToken(ProjectGrammarParser.NUMBER, 0)

        def expression(self):
            return self.getTypedRuleContext(ProjectGrammarParser.ExpressionContext,0)


        def IDENTIFIER(self):
            return self.getToken(ProjectGrammarParser.IDENTIFIER, 0)

        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_negative

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNegative" ):
                return visitor.visitNegative(self)
            else:
                return visitor.visitChildren(self)




    def negative(self):

        localctx = ProjectGrammarParser.NegativeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_negative)
        try:
            self.state = 216
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,23,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 207
                self.match(ProjectGrammarParser.SUBTRACT)
                self.state = 208
                self.match(ProjectGrammarParser.NUMBER)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 209
                self.match(ProjectGrammarParser.SUBTRACT)
                self.state = 210
                self.match(ProjectGrammarParser.T__0)
                self.state = 211
                self.expression()
                self.state = 212
                self.match(ProjectGrammarParser.T__2)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 214
                self.match(ProjectGrammarParser.SUBTRACT)
                self.state = 215
                self.match(ProjectGrammarParser.IDENTIFIER)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArrayContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ProjectGrammarParser.ExpressionContext)
            else:
                return self.getTypedRuleContext(ProjectGrammarParser.ExpressionContext,i)


        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_array

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArray" ):
                return visitor.visitArray(self)
            else:
                return visitor.visitChildren(self)




    def array(self):

        localctx = ProjectGrammarParser.ArrayContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_array)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 218
            self.match(ProjectGrammarParser.T__3)
            self.state = 227
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 2206236754) != 0):
                self.state = 219
                self.expression()
                self.state = 224
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==2:
                    self.state = 220
                    self.match(ProjectGrammarParser.T__1)
                    self.state = 221
                    self.expression()
                    self.state = 226
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)



            self.state = 229
            self.match(ProjectGrammarParser.T__4)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





