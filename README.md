# Python Parser Deliverable 2

Deliverable 2 implements conditional statements and if/else/elif blocks
Deliverable 1 implemented arithmetic and assignment operators

## How to run:
`python main.py project_deliverable_2.py`

This prints the parsing tree of project_deliverable_2 in plain text to the terminal.

If you wish to view the tree in a more human readable way, visit http://lab.antlr.org/ \
Delete all contents of the lexer tab \
Copy paste the contents of ProjectGrammar.g4 into the parser tab \
Copy paste the contents of project_deliverable_2.py into the input tab \
Click run and view the tree 

If grammar needs to be regenerated, run: \
`antlr4 -Dlanguage=Python3 -visitor -no-listener -o generated ProjectGrammar.g4`