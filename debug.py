from antlr4 import FileStream
from generated.ProjectGrammarLexer import ProjectGrammarLexer

input_stream = FileStream("project_deliverable_3.py")
lexer = ProjectGrammarLexer(input_stream)

'''
while True:
    token = lexer.nextToken()

    if token.type == -1:
        token_name = "EOF"
    elif token.type >= len(lexer.symbolicNames):
        token_name = f"UNKNOWN ({token.type})"
    else:
        token_name = lexer.symbolicNames[token.type]

    print(token_name, repr(token.text))

    if token.type == -1:
        break
'''

while True:
    token = lexer.nextToken()

    print(token.type, repr(token.text))

    if token.type == -1:
        break