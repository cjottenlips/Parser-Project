import sys

from antlr4 import *
from antlr4.error.ErrorListener import ErrorListener

from generated.ProjectGrammarLexer import ProjectGrammarLexer
from generated.ProjectGrammarParser import ProjectGrammarParser


# Tracks syntax errors from the lexer and parser
class SyntaxErrorCounter(ErrorListener):
    def __init__(self):
        self.error_count = 0

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        print(f"Syntax error at line {line}, column {column}: {msg}")
        self.error_count += 1


# Make sure a source file was provided
if len(sys.argv) != 2:
    print("Usage: python main.py <source_file>")
    sys.exit(1)

source_file = sys.argv[1]

# Read the source file
try:
    with open(source_file, "r") as file:
        input_stream = InputStream(file.read())
except FileNotFoundError:
    print(f"Error: Could not find file '{source_file}'")
    sys.exit(1)


# Create the lexer and track lexer errors
lexer = ProjectGrammarLexer(input_stream)

lexer_errors = SyntaxErrorCounter()
lexer.removeErrorListeners()
lexer.addErrorListener(lexer_errors)


# Create the parser and track parser errors
token_stream = CommonTokenStream(lexer)
parser = ProjectGrammarParser(token_stream)

parser_errors = SyntaxErrorCounter()
parser.removeErrorListeners()
parser.addErrorListener(parser_errors)


# Parse the program and generate its parse tree
tree = parser.program()


# Display the results
total_errors = lexer_errors.error_count + parser_errors.error_count

if total_errors == 0:
    print(f"\nSuccessfully parsed: {source_file}")
    print("\nParse Tree:")
    print(tree.toStringTree(recog=parser))
else:
    print(f"\nFailed to parse: {source_file}")
    print(f"Total syntax errors: {total_errors}")
    sys.exit(1)
