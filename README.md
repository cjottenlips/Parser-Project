# Python Parser Project

#### Written by CJ Ottenlips

## Overview:

This project seeks to implement a grammar that can parse Python version 3 and up, \
using antlr4 as the basis for doing so. This project is split into 3 deliverables \
which you can see below, and all culminate in the final version of ProjectGrammar.g4:

- Deliverable 1 implemented arithmetic and assignment operators
- Deliverable 2 implemented conditional statements and if/else/elif blocks
- Deliverable 3 implemented looping, comments, and nested structures

## How to run:

In order to run this parser, you will first need to download [Python Version 3](https://www.python.org/downloads/) or higher \
and you will also need to download the [Antlr4 Runtime Environment for Python](https://www.antlr.org/download.html). \
For further help, check this [YouTube video](https://www.youtube.com/watch?v=7GRVUPExumc) or other guides online

Once you have all the requirements to run the program, type the following command in your terminal from project root: \
`python main.py project_deliverable_3.py`

This prints the parsing tree of project_deliverable_3.py in plain text to the terminal.

If you wish to view the tree in a more human readable way, visit [Antlr Lab](http://lab.antlr.org/) \
Delete all contents from the lexer, parser, and input tabs \
Copy paste the contents of ProjectGrammar.g4 into the parser tab \
Copy paste the contents of project_deliverable_3.py into the input tab \
Click run and view the tree 

If the grammar file has been changed at all and needs to be regenerated, run: \
`antlr4 -Dlanguage=Python3 -visitor -no-listener -o generated ProjectGrammar.g4`

### Additional notes on running:
If you'd like, you can run the following command to check the token number \
of all generated tokens:

`python debug.py`

Additionally, if you wish to view earlier versions of the grammar, you can \
visit the prior_deliverables folder, or visit the GitHub repo for this project:

[GitHub Repo](https://github.com/cjottenlips/Parser-Project)
