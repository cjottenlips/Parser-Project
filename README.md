# Python Parser Deliverable 3

Deliverable 3 implements looping, comments, and nested structures
Deliverable 2 implements conditional statements and if/else/elif blocks
Deliverable 1 implemented arithmetic and assignment operators

## How to run:
`python main.py project_deliverable_3.py`

This prints the parsing tree of project_deliverable_3 in plain text to the terminal.

If you wish to view the tree in a more human readable way, visit http://lab.antlr.org/ \
Delete all contents of the lexer tab \
Copy paste the contents of ProjectGrammar.g4 into the parser tab \
Copy paste the contents of project_deliverable_3.py into the input tab \
Click run and view the tree 

If grammar needs to be regenerated, run: \
`antlr4 -Dlanguage=Python3 -visitor -no-listener -o generated ProjectGrammar.g4`

### Additional notes on running:
If you'd like, you can run the following command to check the token number \
of all generated tokens: \

`python debug.py`

Additionally, if you wish to view earlier versions of the grammar, you can \
visit the prior_deliverables folder, or visit the GitHub repo for this project: \

[GitHub Repo](https://github.com/cjottenlips/Parser-Project)