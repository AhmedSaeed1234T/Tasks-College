# Programming Problems - Fetch a Web Page Title 
import requests 
from bs4 import BeautifulSoup 
url = "https://ahmed.com" 
r = requests.get(url) 
soup = BeautifulSoup(r.text, "html.parser") 
print(soup.title.text) 
# - Extract All Links 
import requests 
from bs4 import BeautifulSoup 
r = requests.get("https://ahmed.com") 
soup = BeautifulSoup(r.text, "html.parser") 
for a in soup.find_all("a"): 
 print(a.get("href"))
# - Extract a Table 
from bs4 import BeautifulSoup 
html = """ 
<table> 
<tr><th>Name</th><th>Age</th></tr> 
<tr><td>Alice</td><td>25</td></tr> 
<tr><td>Bob</td><td>30</td></tr> 
</table> 
""" 
soup = BeautifulSoup(html, "html.parser") 
rows = [] 
for tr in soup.find_all("tr"): 
 cells = [td.text for td in tr.find_all(["th","td"])] 
rows.append(cells) 
print(rows)
# - Automate Google Search 
from selenium import webdriver 
from selenium.webdriver.common.keys import Keys 
driver = webdriver.Chrome() 
driver.get("https://google.com") 
box = driver.find_element("name", "q") 
box.send_keys("Python Web Scraping") 
box.send_keys(Keys.RETURN) 
print(driver.title) 
driver.quit() 
# - Save Scraped Data to CSV 
from bs4 import BeautifulSoup 
import csv 
html = """ 
<ul> 
    <li>Apple</li> 
    <li>Banana</li> 
    <li>Cherry</li> 
</ul> 
""" 
soup = BeautifulSoup(html, "html.parser") 
items = [li.text for li in soup.find_all("li")] 
with open("Cats.csv", "w", newline="") as f: 
    w = csv.writer(f) 
    w.writerow(["Fruit"]) 
    for item in items: 
        w.writerow([item]) 
 
