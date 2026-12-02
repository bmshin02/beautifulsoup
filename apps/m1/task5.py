from bs4 import BeautifulSoup
import argparse

parser = argparse.ArgumentParser(description="find parent list item of a link")
parser.add_argument("input", help="path to input HTML or XML file")
args = parser.parse_args()

with open(args.input, "r", encoding="utf-8") as file:
    markup = file.read()

if args.input.lower().endswith(".xml"): 
    parser_name = "xml"
else: 
    parser_name = "html.parser"

soup = BeautifulSoup(markup, parser_name)

link = soup.find("a", href="controlflow.html")
if link is None: 
    print("the link was not found") 

else:
    parent = link.find_parent("li")

    if parent is None:
        print("the link is not inside a list item")
    else: 
        print(parent)