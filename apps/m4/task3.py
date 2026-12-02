from bs4 import BeautifulSoup, Tag
import argparse


parser = argparse.ArgumentParser(description="Print all tags by iterating over the soup")
parser.add_argument("input", help="path to input HTML or XML file")
args = parser.parse_args()

with open(args.input, "r", encoding="utf-8") as file:
    markup = file.read()

if args.input.lower().endswith(".xml"):
    parser_name = "xml"
else:
    parser_name = "html.parser"

soup = BeautifulSoup(markup, parser_name)

for node in soup:
    if isinstance(node, Tag):
        print(node)
