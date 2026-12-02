from bs4 import BeautifulSoup
import argparse
from pathlib import Path


parser = argparse.ArgumentParser(description="change the bold tag to block quote tags")
parser.add_argument("input", help="Path to the input HTML file")
parser.add_argument("--output", required=True, help="Path to the output file")
args = parser.parse_args()

if Path(args.input).resolve() == Path(args.output).resolve():
    parser.error("Input and output must be different files.")

with open(args.input, "r", encoding="utf-8") as file:
    html = file.read()

if args.input.lower().endswith(".xml"):
    parser_name = "xml"
else:
    parser_name = "html.parser"

soup = BeautifulSoup(html, parser_name)

bold_tags = soup.find_all("b")

for tag in bold_tags:
    tag.name = "blockquote"

formatted_html = soup.prettify()

with open(args.output, "w", encoding="utf-8") as file:
    file.write(formatted_html)

