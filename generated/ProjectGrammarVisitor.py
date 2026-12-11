# Generated from ProjectGrammar.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .ProjectGrammarParser import ProjectGrammarParser
else:
    from ProjectGrammarParser import ProjectGrammarParser

# This class defines a complete generic visitor for a parse tree produced by ProjectGrammarParser.

class ProjectGrammarVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by ProjectGrammarParser#program.
    def visitProgram(self, ctx:ProjectGrammarParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ProjectGrammarParser#statement.
    def visitStatement(self, ctx:ProjectGrammarParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ProjectGrammarParser#assignment.
    def visitAssignment(self, ctx:ProjectGrammarParser.AssignmentContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ProjectGrammarParser#assignmentOperator.
    def visitAssignmentOperator(self, ctx:ProjectGrammarParser.AssignmentOperatorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ProjectGrammarParser#conditionalStatement.
    def visitConditionalStatement(self, ctx:ProjectGrammarParser.ConditionalStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ProjectGrammarParser#loopStatement.
    def visitLoopStatement(self, ctx:ProjectGrammarParser.LoopStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ProjectGrammarParser#whileStatement.
    def visitWhileStatement(self, ctx:ProjectGrammarParser.WhileStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ProjectGrammarParser#forStatement.
    def visitForStatement(self, ctx:ProjectGrammarParser.ForStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ProjectGrammarParser#codeBlock.
    def visitCodeBlock(self, ctx:ProjectGrammarParser.CodeBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ProjectGrammarParser#functionCall.
    def visitFunctionCall(self, ctx:ProjectGrammarParser.FunctionCallContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ProjectGrammarParser#expression.
    def visitExpression(self, ctx:ProjectGrammarParser.ExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ProjectGrammarParser#orExpression.
    def visitOrExpression(self, ctx:ProjectGrammarParser.OrExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ProjectGrammarParser#andExpression.
    def visitAndExpression(self, ctx:ProjectGrammarParser.AndExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ProjectGrammarParser#notExpression.
    def visitNotExpression(self, ctx:ProjectGrammarParser.NotExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ProjectGrammarParser#comparisonExpression.
    def visitComparisonExpression(self, ctx:ProjectGrammarParser.ComparisonExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ProjectGrammarParser#additiveExpression.
    def visitAdditiveExpression(self, ctx:ProjectGrammarParser.AdditiveExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ProjectGrammarParser#multiplicativeExpression.
    def visitMultiplicativeExpression(self, ctx:ProjectGrammarParser.MultiplicativeExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ProjectGrammarParser#primaryExpression.
    def visitPrimaryExpression(self, ctx:ProjectGrammarParser.PrimaryExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ProjectGrammarParser#negative.
    def visitNegative(self, ctx:ProjectGrammarParser.NegativeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ProjectGrammarParser#array.
    def visitArray(self, ctx:ProjectGrammarParser.ArrayContext):
        return self.visitChildren(ctx)



del ProjectGrammarParser