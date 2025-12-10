import httplib2
from bs4 import BeautifulSoup, SoupStrainer

http = httplib2.Http()
status, response = http.request('https://www.theguardian.com/world/2024/jun/25/all')

for link in BeautifulSoup(response, parse_only=SoupStrainer('a')):
    if link.has_attr('href'):
        href_value = link.get('href')
        if "ukraine" in str(href_value):
            if "russia" in str(href_value):
                if "war" in str(href_value):
                    print("HREF:", href_value)