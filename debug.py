from antlr4 import FileStream
from generated.ProjectGrammarLexer import ProjectGrammarLexer

input_stream = FileStream("project_deliverable_3.py")
lexer = ProjectGrammarLexer(input_stream)

# Prints token number of each token
while True:
    token = lexer.nextToken()

    print(token.type, repr(token.text))

    if token.type == -1:
        break