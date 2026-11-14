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
        4,1,21,97,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,1,0,5,0,20,8,0,10,0,12,0,23,9,0,1,0,1,0,4,0,27,
        8,0,11,0,12,0,28,5,0,31,8,0,10,0,12,0,34,9,0,1,0,3,0,37,8,0,1,0,
        5,0,40,8,0,10,0,12,0,43,9,0,1,0,1,0,1,1,1,1,1,2,1,2,1,2,1,2,1,3,
        1,3,1,4,1,4,1,5,1,5,1,5,5,5,60,8,5,10,5,12,5,63,9,5,1,6,1,6,1,6,
        5,6,68,8,6,10,6,12,6,71,9,6,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,
        3,7,82,8,7,1,8,1,8,1,8,1,8,5,8,88,8,8,10,8,12,8,91,9,8,3,8,93,8,
        8,1,8,1,8,1,8,0,0,9,0,2,4,6,8,10,12,14,16,0,3,1,0,17,21,1,0,12,13,
        1,0,14,16,101,0,21,1,0,0,0,2,46,1,0,0,0,4,48,1,0,0,0,6,52,1,0,0,
        0,8,54,1,0,0,0,10,56,1,0,0,0,12,64,1,0,0,0,14,81,1,0,0,0,16,83,1,
        0,0,0,18,20,5,11,0,0,19,18,1,0,0,0,20,23,1,0,0,0,21,19,1,0,0,0,21,
        22,1,0,0,0,22,32,1,0,0,0,23,21,1,0,0,0,24,26,3,2,1,0,25,27,5,11,
        0,0,26,25,1,0,0,0,27,28,1,0,0,0,28,26,1,0,0,0,28,29,1,0,0,0,29,31,
        1,0,0,0,30,24,1,0,0,0,31,34,1,0,0,0,32,30,1,0,0,0,32,33,1,0,0,0,
        33,36,1,0,0,0,34,32,1,0,0,0,35,37,3,2,1,0,36,35,1,0,0,0,36,37,1,
        0,0,0,37,41,1,0,0,0,38,40,5,11,0,0,39,38,1,0,0,0,40,43,1,0,0,0,41,
        39,1,0,0,0,41,42,1,0,0,0,42,44,1,0,0,0,43,41,1,0,0,0,44,45,5,0,0,
        1,45,1,1,0,0,0,46,47,3,4,2,0,47,3,1,0,0,0,48,49,5,7,0,0,49,50,3,
        6,3,0,50,51,3,8,4,0,51,5,1,0,0,0,52,53,7,0,0,0,53,7,1,0,0,0,54,55,
        3,10,5,0,55,9,1,0,0,0,56,61,3,12,6,0,57,58,7,1,0,0,58,60,3,12,6,
        0,59,57,1,0,0,0,60,63,1,0,0,0,61,59,1,0,0,0,61,62,1,0,0,0,62,11,
        1,0,0,0,63,61,1,0,0,0,64,69,3,14,7,0,65,66,7,2,0,0,66,68,3,14,7,
        0,67,65,1,0,0,0,68,71,1,0,0,0,69,67,1,0,0,0,69,70,1,0,0,0,70,13,
        1,0,0,0,71,69,1,0,0,0,72,82,5,8,0,0,73,82,5,9,0,0,74,82,5,7,0,0,
        75,82,5,6,0,0,76,82,3,16,8,0,77,78,5,1,0,0,78,79,3,8,4,0,79,80,5,
        2,0,0,80,82,1,0,0,0,81,72,1,0,0,0,81,73,1,0,0,0,81,74,1,0,0,0,81,
        75,1,0,0,0,81,76,1,0,0,0,81,77,1,0,0,0,82,15,1,0,0,0,83,92,5,3,0,
        0,84,89,3,8,4,0,85,86,5,4,0,0,86,88,3,8,4,0,87,85,1,0,0,0,88,91,
        1,0,0,0,89,87,1,0,0,0,89,90,1,0,0,0,90,93,1,0,0,0,91,89,1,0,0,0,
        92,84,1,0,0,0,92,93,1,0,0,0,93,94,1,0,0,0,94,95,5,5,0,0,95,17,1,
        0,0,0,10,21,28,32,36,41,61,69,81,89,92
    ]

class ProjectGrammarParser ( Parser ):

    grammarFileName = "ProjectGrammar.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'('", "')'", "'['", "','", "']'", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "'+'", "'-'", "'*'", "'/'", "'%'", "'='", 
                     "'+='", "'-='", "'*='", "'/='" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "BOOL", "IDENTIFIER", "NUMBER", 
                      "STRING", "WHITESPACE", "NEWLINE", "ADD", "SUBTRACT", 
                      "MULTIPLY", "DIVIDE", "MODULUS", "ASSIGN", "ADD_ASSIGN", 
                      "SUBTRACT_ASSIGN", "MULTIPLY_ASSIGN", "DIVIDE_ASSIGN" ]

    RULE_program = 0
    RULE_statement = 1
    RULE_assignment = 2
    RULE_assignmentOperator = 3
    RULE_expression = 4
    RULE_additiveExpression = 5
    RULE_multiplicativeExpression = 6
    RULE_primaryExpression = 7
    RULE_array = 8

    ruleNames =  [ "program", "statement", "assignment", "assignmentOperator", 
                   "expression", "additiveExpression", "multiplicativeExpression", 
                   "primaryExpression", "array" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    T__3=4
    T__4=5
    BOOL=6
    IDENTIFIER=7
    NUMBER=8
    STRING=9
    WHITESPACE=10
    NEWLINE=11
    ADD=12
    SUBTRACT=13
    MULTIPLY=14
    DIVIDE=15
    MODULUS=16
    ASSIGN=17
    ADD_ASSIGN=18
    SUBTRACT_ASSIGN=19
    MULTIPLY_ASSIGN=20
    DIVIDE_ASSIGN=21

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
            self.state = 21
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,0,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 18
                    self.match(ProjectGrammarParser.NEWLINE) 
                self.state = 23
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,0,self._ctx)

            self.state = 32
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,2,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 24
                    self.statement()
                    self.state = 26 
                    self._errHandler.sync(self)
                    _alt = 1
                    while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                        if _alt == 1:
                            self.state = 25
                            self.match(ProjectGrammarParser.NEWLINE)

                        else:
                            raise NoViableAltException(self)
                        self.state = 28 
                        self._errHandler.sync(self)
                        _alt = self._interp.adaptivePredict(self._input,1,self._ctx)
             
                self.state = 34
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,2,self._ctx)

            self.state = 36
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==7:
                self.state = 35
                self.statement()


            self.state = 41
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==11:
                self.state = 38
                self.match(ProjectGrammarParser.NEWLINE)
                self.state = 43
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 44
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
            self.enterOuterAlt(localctx, 1)
            self.state = 46
            self.assignment()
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
            self.state = 48
            self.match(ProjectGrammarParser.IDENTIFIER)
            self.state = 49
            self.assignmentOperator()
            self.state = 50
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
            self.state = 52
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 4063232) != 0)):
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


    class ExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def additiveExpression(self):
            return self.getTypedRuleContext(ProjectGrammarParser.AdditiveExpressionContext,0)


        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_expression

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExpression" ):
                return visitor.visitExpression(self)
            else:
                return visitor.visitChildren(self)




    def expression(self):

        localctx = ProjectGrammarParser.ExpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_expression)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 54
            self.additiveExpression()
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
        self.enterRule(localctx, 10, self.RULE_additiveExpression)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 56
            self.multiplicativeExpression()
            self.state = 61
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==12 or _la==13:
                self.state = 57
                _la = self._input.LA(1)
                if not(_la==12 or _la==13):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 58
                self.multiplicativeExpression()
                self.state = 63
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
        self.enterRule(localctx, 12, self.RULE_multiplicativeExpression)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 64
            self.primaryExpression()
            self.state = 69
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 114688) != 0):
                self.state = 65
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 114688) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 66
                self.primaryExpression()
                self.state = 71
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

        def array(self):
            return self.getTypedRuleContext(ProjectGrammarParser.ArrayContext,0)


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
        self.enterRule(localctx, 14, self.RULE_primaryExpression)
        try:
            self.state = 81
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [8]:
                self.enterOuterAlt(localctx, 1)
                self.state = 72
                self.match(ProjectGrammarParser.NUMBER)
                pass
            elif token in [9]:
                self.enterOuterAlt(localctx, 2)
                self.state = 73
                self.match(ProjectGrammarParser.STRING)
                pass
            elif token in [7]:
                self.enterOuterAlt(localctx, 3)
                self.state = 74
                self.match(ProjectGrammarParser.IDENTIFIER)
                pass
            elif token in [6]:
                self.enterOuterAlt(localctx, 4)
                self.state = 75
                self.match(ProjectGrammarParser.BOOL)
                pass
            elif token in [3]:
                self.enterOuterAlt(localctx, 5)
                self.state = 76
                self.array()
                pass
            elif token in [1]:
                self.enterOuterAlt(localctx, 6)
                self.state = 77
                self.match(ProjectGrammarParser.T__0)
                self.state = 78
                self.expression()
                self.state = 79
                self.match(ProjectGrammarParser.T__1)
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
        self.enterRule(localctx, 16, self.RULE_array)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 83
            self.match(ProjectGrammarParser.T__2)
            self.state = 92
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 970) != 0):
                self.state = 84
                self.expression()
                self.state = 89
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==4:
                    self.state = 85
                    self.match(ProjectGrammarParser.T__3)
                    self.state = 86
                    self.expression()
                    self.state = 91
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)



            self.state = 94
            self.match(ProjectGrammarParser.T__4)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





