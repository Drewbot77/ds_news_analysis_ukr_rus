import requests
from bs4 import BeautifulSoup
url = 'https://www.theguardian.com/world/2023/jul/17/russia-ukraine-war-at-a-glance-what-we-know-on-day-509-of-the-invasion'
r = requests.get(url)
html_contents = r.text
html_soup = BeautifulSoup(html_contents, 'html.parser')
print('------------ Stories ------------')
# Find the first five cite elements with a citation class
stories = html_soup.find_all('p', class_="dcr-xc4rat")
for story in stories:
    print(story.get_text())
    print('-------------------------------------')
    
    