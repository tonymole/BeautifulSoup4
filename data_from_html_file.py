from bs4 import BeautifulSoup  #  Need to  .. pip install beautifulsoup4

# HTML From File

with open("index.html", "r") as f:
    doc = BeautifulSoup(f, "html.parser")

print(doc.prettify())  #  Shows html in the Terminal window

tag = doc.title
print(tag.string)

tags = doc.find_all("p")[0]  # Finds all the first <p> tags

print(tags.find_all("b"))  # Finds all the <b>'s in the first <p>
