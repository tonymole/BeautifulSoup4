#  Need to  .. pip install beautifulsoup4
from bs4 import BeautifulSoup

#  Need to  .. pip install requests
import requests

#  Use a current vaild webpage address
url = "https://www.newegg.ca/gigabyte-windforce-gv-n506twf2-16gd-geforce-rtx-5060-ti-16gb-graphics-card-double-fans/p/N82E16814932791"

result = requests.get(url)
doc = BeautifulSoup(result.text, "html.parser")
print(doc.prettify())
#  This will display the entire webpages html code

prices = doc.find_all(string="$")
print(prices)
#  returns ... ['$']

parent = prices[0].parent
print(parent)
#  returns ... <div class="price-current"><span class="price-current-label"></span>$<strong>599</strong><sup>.99</sup></div>
#  use the tag name surrounding the required item for the next stage ... strong = 599

strong = parent.find("strong")
print(strong.string)
#  returns ... 599

sup = parent.find("sup")
print(sup.string)
#  returns ... .99

item_price = float(strong.string + sup.string)
print(item_price)
#  returns ... 599.99 as number

#  use veiw sorce from webpage to find the tag before the item description
name_tag = doc.find("h1", {"class": "product-title"})
print(name_tag)
#  returns ... <h1 class="product-title">GIGABYTE WindForce GeForce RTX 5060 Ti 16GB GDDR7 PCI Express 5.0 x8 ATX Graphics Card GV-N506TWF2-16GD</h1>

print(
    name_tag.get_text(strip=True)
)  #  .get_text(strip=True) pulls out all the text from the tag
#  returns ... GIGABYTE WindForce GeForce RTX 5060 Ti 16GB GDDR7 PCI Express 5.0 x8 ATX Graphics Card GV-N506TWF2-16GD
