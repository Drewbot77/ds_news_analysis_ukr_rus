import datetime
import requests
import httplib2
from bs4 import BeautifulSoup, SoupStrainer

http = httplib2.Http()


start_date = datetime.date(2022, 2, 21)
loopDate = start_date
monDict = {1:'jan', 2:'feb', 3:'mar', 4:'apr', 5:'may', 6:'jun', 7:'jul', 8:'aug', 9:'sep', 10:'oct', 11:'nov', 12:'dec'}
missingDates = []
url_start = 'https://www.theguardian.com/world/'
url_end = '/all'
fileName = 'UKR_RUS_Stories' + str(datetime.date.today()) + '.txt'
story_links = list()

while loopDate < datetime.date.today():
    day_links =list()
    yearInp, monInp, dayInp = loopDate.year, loopDate.month, loopDate.day
    if dayInp < 10:
        modInp = '0' + str(dayInp)
    else:
        modInp = dayInp
    
    url = url_start + str(yearInp) + "/" + str(monDict[monInp]) + "/" + str(modInp) + url_end
    response = requests.get(url,timeout=5)
    link_menu = response.text
    for link in BeautifulSoup(link_menu, parse_only=SoupStrainer('a'), features="html.parser"):
        if link.has_attr('href'):
            href_value = link.get('href')
            bob = str(href_value)                           
            if "ukraine" in bob and "war" in bob:
                if "video" in str(href_value):
                    print("video present at: " + str(href_value))        
                else:
                    day_links.append(href_value)
            
            elif "ukraine" in bob and "invasion" in bob:
                if "video" in str(href_value):
                    print("video present at: " + str(href_value)) 
                else:
                    day_links.append(href_value)
                    # break
            elif "ukraine" in bob and "russia" in bob:
                if "video" in str(href_value):
                    print("video present at: " + str(href_value))
                    # break
                else:
                    day_links.append(href_value)
                    # break
            elif "ukraine" in bob and "putin" in bob:
                if "video" in str(href_value):
                    print("video present at: " + str(href_value))
                    # break
                else:
                    day_links.append(href_value)
                    # break
                
            else:
                continue
                # break
    
    # For loop should continue here
    link_set_list = list(set(day_links))
    

    if link_set_list:
        for ulink in link_set_list: 
            r = requests.get(ulink, timeout=5)
            # r.raise_for_status()
            html_contents = r.text
            html_soup = BeautifulSoup(html_contents, 'html.parser')
            # Find all Stories from the Given page
            stories = html_soup.find_all('p', class_ ="dcr-130mj7b")
            with open(fileName, 'a', encoding="utf-8") as f:
                f.write('\n')
                f.write('Stories from '+ str(loopDate) + ' Source: ' + str(ulink) + ': ')
                f.write('\n')
                f.write('\n')
                for story in stories:
                    f.write(story.get_text())
                    f.write('\n')
                    
        print(str(loopDate) + "....DONE!")     
    else:
        missingDates.append(url)

    loopDate = loopDate + datetime.timedelta(days=1)

print('Finished, here are the missing dates:')
for date in missingDates:
    print(date)