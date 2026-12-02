# Milestone 1

## Task 1

For task 1, I read an HTML or XML file and save a prettified version of it to another file. I use argparse so I can give the input and output filenames from the command line.

First, I open the input file and read its contents. Then I use BeautifulSoup to turn the text into a tree. If the filename ends with .xml, I use the XML parser. Otherwise, I use html.parser. I call soup.prettify() to turn the tree back into text with indentation and line breaks, then write that text to the output file.

I also check that the input and output paths are different so I do not accidentally overwrite the original file. I use with open so the files close automatically when I am done with them.

To run it from the repository folder with the virtual environment activated:

```bash
python apps/m1/task1.py test-inputs/example.html --output test-outputs/example-pretty.html
```

For XML:

```bash
python apps/m1/task1.py test-inputs/note.xml --output test-outputs/note-pretty.xml
```

The script was tested with example.html and note.xml. Both runs created prettified output files successfully. It currently reads input as UTF-8 text.

Example contents of note-pretty.xml (the script writes a file rather than printing the markup):

```xml
<?xml version="1.0" encoding="utf-8"?>
<note>
 <to>
  Tove
 </to>
 <from>
  Jani
 </from>
 <heading>
  Reminder
 </heading>
 <body>
  Don't forget me this weekend!
 </body>
</note>
```

## Task 2

For task 2, I print all the anchor tags in an HTML or XML file. I give the input filename from the command line, read the file, and use BeautifulSoup to build the tree like in task 1.

I use soup.find_all("a") to find every <a> tag. Then I use a for loop to print each complete tag, including its attributes and contents. The href attribute gives the link destination. This task prints to the terminal, so it does not need an output file.

To run it:

```bash
python apps/m1/task2.py test-inputs/python-index.html
```

I also tried cd-catalog.xml. It has no anchor tags, so the script prints nothing. This is expected because there are no matches for the loop to print.

Example terminal output (first matching anchor; more tags follow):

```html
<a class="nav-logo" href="https://www.python.org/">
<img alt="Python logo" src="../_static/py.svg"/>
</a>
```

## Task 3

For task 3, I print all the tags in the document. I use soup.find_all(True), which matches every tag instead of searching for one tag name. Then I loop through the results and print each complete tag. Printing a parent tag includes its contents, so some markup appears again when I print its child tags.

To run it:

```bash
python apps/m1/task3.py test-inputs/note.xml
```

The script printed all 5 tags in note.xml.

Example terminal output:

```xml
<note>
<to>Tove</to>
<from>Jani</from>
<heading>Reminder</heading>
<body>Don't forget me this weekend!</body>
</note>
<to>Tove</to>
<from>Jani</from>
<heading>Reminder</heading>
<body>Don't forget me this weekend!</body>
```

## Task 4

For task 4, I print the tags that have an id attribute. I use soup.find_all(id=True) to find them with a single API call. True means the attribute exists, so I do not need to know its value. Then I print each matching tag.

To run it:

```bash
python apps/m1/task4.py test-inputs/python-index.html
```

The script printed all 10 tags with an id attribute in python-index.html.

Example terminal output (first matching tag; more tags follow):

```html
<link href="../_static/pygments_dark.css?v=0fc419ee" id="pygments_dark_css" media="(prefers-color-scheme: dark)" rel="stylesheet" type="text/css"/>
```

## Task 5

For task 5, I find which list item contains a specific hyperlink. First, I use soup.find("a", href="controlflow.html") to find the first link to that page. Then I use link.find_parent("li") to move up the tree and find the nearest list item containing the link.

I print the whole list item, which also includes its nested list of sections. This lets me see the link's surrounding entry in the tutorial contents. I also check for None so the script prints a message if the link or its parent list item is missing.

To run it:

```bash
python apps/m1/task5.py test-inputs/python-index.html
```

The script found and printed the list item for More Control Flow Tools. This example looks for a specific link in python-index.html, so other files might not contain that link.

Example terminal output (first line only; the nested list continues after this):

```html
<li class="toctree-l1"><a class="reference internal" href="controlflow.html">4. More Control Flow Tools</a><ul>
```

## Task 6

For task 6, I change every bold tag to a blockquote tag. I find the tags with soup.find_all("b") and loop through them. Setting tag.name = "blockquote" changes the tag name while keeping its attributes and contents.

These changes happen in the BeautifulSoup tree. After the loop, I use soup.prettify() and save the modified tree to a separate file like in task 1.

To run it:

```bash
python apps/m1/task6.py test-inputs/war-and-peace.html --output test-outputs/war-and-peace-blockquote.html
```

The script changed all 17 bold tags in war-and-peace.html to blockquote tags.

Example excerpt from the saved file. This was originally <b>BOOK ONE: 1805</b>:

```html
<blockquote>
       BOOK ONE: 1805
      </blockquote>
```

## Task 7

For task 7, I give every paragraph the class test. I use soup.find_all("p") to find the paragraphs, then set tag["class"] = ["test"] for each one. This adds the class attribute if it is missing or replaces the existing classes. It does not add test to the old classes.

After changing the tree, I prettify it and save it to another file. The original file stays unchanged.

To run it:

```bash
python apps/m1/task7.py test-inputs/python-index.html --output test-outputs/python-index-test-class.html
```

The output still had all 13 paragraphs, and each one had exactly class="test".

Example paragraph from the saved file:

```html
<p class="test">
       <a href="../whatsnew/changelog.html" title="previous chapter">
        Changelog
       </a>
      </p>
```

## Task 8

For task 8, I use get_text() to extract text without the HTML or XML tags. I call soup.get_text(separator="\n", strip=True). The separator puts a line break between pieces of text, and strip=True removes whitespace from the beginning and end of each piece.

I print the result to the terminal. This is useful when I want the text from a document instead of its markup.

To run it:

```bash
python apps/m1/task8.py test-inputs/note.xml
```

The script printed the text in note.xml without its tags.

Example terminal output:

```text
Tove
Jani
Reminder
Don't forget me this weekend!
```

## Very large file test

I tested task 1 with a Wikipedia XML dump on October 12, 2026. I downloaded the first English Wikipedia articles dump part from [Wikimedia](https://dumps.wikimedia.org/enwiki/latest/enwiki-latest-pages-articles-multistream1.xml-p1p41242.bz2) and decompressed it into test-inputs/enwiki-part1.xml. The compressed download was 300,361,909 bytes. The XML file was 1,133,845,185 bytes, or about 1.13 GB.

I ran this command from the repository folder:

```bash
python apps/m1/task1.py test-inputs/enwiki-part1.xml --output test-outputs/enwiki-part1-pretty.xml
```

The script completed successfully in 34.01 seconds. This time includes reading the file, building the tree, prettifying it, and writing the output. The output was 1,121,238,701 bytes, or about 1.12 GB. Both XML files were checked with a separate XML parser and were well formed. Both contained 27,352 page records, and the last page title was Horn.

For this test, task 1 could process the GB-scale file. This does not mean I tested all eight tasks on this file or that every large file will finish in the same time. The script loads the whole document into memory. A 180-second timeout was used for the test, but the script finished before that limit.

The large input, output, and test records are outside Milestone-1 so they will not be included in the submission ZIP.
