# table_data.py
import urllib3
from bs4 import BeautifulSoup

#create instance to extract from website
http = urllib3.PoolManager()

# Declare a variable containing the URL is going to be scrapped 
URL = 'https://pythonhowtoprogram.com/how-to-extract-table-data-from-webpages-with-example-code-python-3/'

#Extract the data from the website
r = http.request('GET', URL)

#create a map of the site into beautiful soup framework
soup = BeautifulSoup(r.data, 'html.parser')

print("[1]*******")
[ print( item.prettify() ) for item in soup.find_all('table') ]