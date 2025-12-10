import datetime
import requests
from bs4 import BeautifulSoup

dayCo = 1
start_date = datetime.date(2022, 2, 24)
loopDate = start_date
monDict = {1:'jan', 2:'feb', 3:'mar', 4:'apr', 5:'may', 6:'jun', 7:'jul', 8:'aug', 9:'sep', 10:'oct', 11:'nov', 12:'dec'}
missingDates = []
url_start = 'https://www.theguardian.com/world/'
url_mid = ['/russia-ukraine-war-what-we-know-on-day-', #0
           '/russia-ukraine-war-update-what-we-know-on-day-', #1
           '/russia-ukraine-war-latest-what-we-know-on-day-', #2
           '/russia-ukraine-war-at-a-glance-what-we-know-on-day-', #3 
           '/russia-ukraine-war-what-we-know-so-far-day-', #4
           '/ukraine-russia-war-latest-what-we-know-on-day-'] #5

url_end = ['-of-the-russian-invasion', 
           '-of-the-invasion', 
           '-including-the-bucha-killings', 
           '-of-russias-invasion',
           '-russian-invasion',
           '']

i, j = 0, 0

while loopDate < datetime.date.today():
    if dayCo in [15,16,17,18,134,135,136,137,138,139,140,141,142,143]:
        i = 1       #-update-
    elif dayCo in [12]:
        i = 4       #-so-far-
    elif dayCo in [199, 200, 201]:
        i = 5       #ukraine-russia-latest
    elif dayCo == 202 or 151 < dayCo < 161 or 173 < dayCo < 199 or 203 < dayCo < 245:
        i = 2       #-latest-
    elif dayCo < 144 or 148 < dayCo < 152 or 160 < dayCo < 174:
        i = 0       #-what-we-know-
    else:
        i = 3       #-at-a-glance-
    if dayCo in [40]:
        j = 2       #-including-the-bucha-killings
    elif dayCo in [43,77]:
        j = 3       #of-russias-invasion
    elif dayCo in [12]:
        j = 4       #-russian-invasion-
    elif dayCo < 21:
        j = 0       #-of-the-russian-invasion
    elif dayCo > 606:
        j = 5       # (No Ending)
    else:
        j = 1       #-of-the-invasion
    
    if dayCo == 1:
        url = 'https://www.theguardian.com/world/2022/feb/24/russia-has-invaded-ukraine-what-we-know-so-far'
    elif dayCo == 2:
        url = 'https://www.theguardian.com/world/2022/feb/25/russia-ukraine-invasion-why-invade-attack-what-we-know-so-far'
    elif dayCo == 3:
        url = 'https://www.theguardian.com/world/2022/feb/26/russian-forces-advance-inside-ukraine-what-we-know-so-far'
    elif dayCo == 4:
        url = 'https://www.theguardian.com/world/2022/feb/27/kyiv-surrounded-says-mayor-fighting-on-fourth-day-of-russian-invasion-of-ukraine'
    elif dayCo == 5:
        url = 'https://www.theguardian.com/world/2022/feb/28/ukraine-what-we-know-on-day-five-of-russias-invasion'
    elif dayCo == 6:
        url = 'https://www.theguardian.com/world/2022/mar/01/ukraine-what-we-know-day-six-russia-invasion'
    elif dayCo == 7:
        url = 'https://www.theguardian.com/world/2022/mar/02/ukraine-russia-invasion-war-what-we-know-on-day-seven'
    elif dayCo == 8:
        url = 'https://www.theguardian.com/world/2022/mar/03/russia-ukraine-war-russian-invasion-news-what-we-know-so-far-on-day-seven'
    elif dayCo == 9:
        url = 'https://www.theguardian.com/world/2022/mar/04/war-in-ukraine-what-we-know-on-day-nine-of-the-russian-invasion'
    elif dayCo == 10:
        url = 'https://www.theguardian.com/world/2022/mar/05/russia-ukraine-war-what-we-know-on-day-ten-of-the-russian-invasion'
    elif dayCo == 12:
        url = 'https://www.theguardian.com/world/2022/mar/07/ukraine-war-russia-what-we-know-so-far-day-12-russian-invasion'
    elif dayCo == 19:
        url = 'https://www.theguardian.com/world/2022/mar/14/ukraine-war-everything-we-know-on-day-19-of-the-russian-invasion'
    elif dayCo == 158:
        url = 'https://www.theguardian.com/world/2022/jul/31/russia-ukraine-war-latest-what-we-know-on-day-15-of-the-invasion'
    elif dayCo == 200:
        url = 'https://www.theguardian.com/world/2022/sep/11/ukraine-russia-war-latest-what-we-know-on-day-200-of-the-invasion'
    elif dayCo == 203:
        url = 'https://www.theguardian.com/world/2022/sep/14/russia-ukraine-at-a-glance-what-we-know-on-day-203-of-the-invasion'
    elif dayCo == 204:
        url = 'https://www.theguardian.com/world/2022/sep/15/russia-ukraine-war-latest-what-we-know-on-day-204-of-the-invasion'
    elif dayCo == 223:
        url = 'https://www.theguardian.com/world/2022/oct/04/russia-ukraine-war-latest-what-we-know-on-day-223-of-the-invasion'
    elif dayCo == 224:
        url = 'https://www.theguardian.com/world/2022/oct/05/russia-ukraine-war-latest-what-we-know-on-day-223-of-the-invasion'
    elif dayCo == 225:
        url = 'https://www.theguardian.com/world/2022/oct/06/russia-ukraine-war-latest-what-we-know-on-day-225-of-the-invasion'
    elif dayCo == 230:
        url = 'https://www.theguardian.com/world/2022/oct/11/russia-ukraine-war-latest-what-we-know-on-day-230-of-the-invasion'
    elif dayCo == 233:
        url = 'https://www.theguardian.com/world/2022/oct/14/russia-ukraine-war-latest-what-we-know-on-day-233-of-the-invasion'
    elif dayCo == 264:
        url = 'https://www.theguardian.com/world/2022/nov/14/russia-ukraine-war-at-a-glance-what-we-know-on-day-265-of-the-invasion'
    elif dayCo == 271:
        url = 'https://www.theguardian.com/world/2022/nov/21/russia-ukraine-war-at-a-glance-what-we-know-on-day-271of-the-invasion'
    elif dayCo == 312:
        url = 'https://www.theguardian.com/world/2023/jan/01/russia-ukraine-war-at-a-glance-what-we-know-on-day-31-of-the-invasion'
    elif dayCo == 356:
        url = 'https://www.theguardian.com/world/2023/feb/14/russia-ukraine-war-at-a-glance-what-we-know-on-day-35-of-the-invasion'
    elif dayCo == 486:
        url = 'https://www.theguardian.com/world/2023/jun/24/wagner-chief-vows-revenge-on-moscow-what-we-know-so-far'
    elif dayCo == 487:
        url = 'https://www.theguardian.com/world/2023/jun/25/wagner-chief-agrees-to-go-to-belarus-after-calling-off-rebellion-what-we-know-so-far'
    elif dayCo == 536:
        url = 'https://www.theguardian.com/world/2023/aug/13/russia-ukraine-war-at-a-glance-what-we-know-on-day-53-of-the-invasion'
    elif dayCo == 547:
        url = 'https://www.theguardian.com/world/2023/aug/24/at-a-glance-wagner-boss-yevgeny-prigozhin-dead-in-plane-crash-what-we-know-so-far'
    elif dayCo == 599:
        url = 'https://www.theguardian.com/world/2023/oct/15/russia-ukraine-war-at-a-glance-what-we-know-on-day-5998-of-the-invasion'
    elif dayCo == 646:
        url = 'https://www.theguardian.com/world/2023/dec/01/russia-ukraine-war-at-a-glance-what-we-know-on-day-646'
    elif dayCo == 680:
        url = 'https://www.theguardian.com/world/2024/jan/04/russia-ukraine-war-at-glance-what-we-know-on-day-680'
    elif dayCo == 696:
        url = 'https://www.theguardian.com/world/2024/jan/20/russia-ukraine-war-at-a-glance-what-we-know-on-day-695'
    elif dayCo == 730:
        url = 'https://www.theguardian.com/world/2024/feb/23/russia-ukraine-war-at-a-glance-what-we-know-on-day-729'
    elif dayCo == 731:
        url = 'https://www.theguardian.com/world/2024/feb/24/russia-ukraine-war-at-a-glance-what-we-know-on-day-730'
    elif dayCo == 732:
        url = 'https://www.theguardian.com/world/2024/feb/25/russia-ukraine-war-at-a-glance-what-we-know-on-day-731'
    elif dayCo == 734:
        url = 'https://www.theguardian.com/world/2024/feb/27/russia-ukraine-war-live-what-we-know-on-day-734'
    elif dayCo == 735:
        url = 'https://www.theguardian.com/world/2024/feb/28/russia-ukraine-war-live-what-we-know-on-day-735'
    elif dayCo == 741:
        url = 'https://www.theguardian.com/world/2024/mar/05/ukraine-russia-war-briefing-taurus-missiles-germany'
    elif dayCo == 742:
        url = 'https://www.theguardian.com/world/2024/mar/06/ukraine-war-briefing-macron-says-dont-be-cowards-as-he-digs-in-over-ground-troop-s'
    elif dayCo == 743:
        url = 'https://www.theguardian.com/world/2024/mar/07/ukraine-war-briefing-forces-rebuilding-for-counter-offensives-says-ukrainian-general'
    elif dayCo == 744:
        url = 'https://www.theguardian.com/world/2024/mar/08/ukraine-war-briefing-respite-for-conscripts-as-zelenskiy-signs-discharge-decree'
    elif dayCo == 745:
        url = 'https://www.theguardian.com/world/2024/mar/09/ukraine-war-briefing-russian-forces-occupying-ukraine-use-torture-as-policy-says-un-expert'
    elif dayCo == 746:
        url = 'https://www.theguardian.com/world/2024/mar/10/ukraine-war-briefing-pope-urges-ukraine-to-have-courage-of-white-flag-and-negotiate-end-to-war'
    elif dayCo == 747:
        url = 'https://www.theguardian.com/world/2024/mar/11/ukraine-war-briefing-russia-pope-francis-white-flag'
    elif dayCo == 748:
        url = 'https://www.theguardian.com/world/2024/mar/12/ukraine-war-briefing-russian-advances-stopped-says-zelenskiy-we-have-recovered-our-situation-in-the-east'
    elif dayCo == 749:
        url = 'https://www.theguardian.com/world/2024/mar/13/ukraine-war-briefing-biden-scrapes-together-300m-more-for-ukraine-weapons'
    elif dayCo == 750:
        url = 'https://www.theguardian.com/world/2024/mar/14/ukraine-russia-war-update-today-aid-putin-zelenskiy'
    else:
        yearInp, monInp, dayInp = loopDate.year, loopDate.month, loopDate.day
        if dayInp < 10:
            modInp = '0' + str(dayInp)
        else:
            modInp = dayInp
        url = url_start + str(yearInp) + "/" + str(monDict[monInp]) + "/" + str(modInp) + url_mid[i] + str(dayCo) + url_end[j]
    try:
        r = requests.get(url,timeout=3)
        r.raise_for_status()
    except requests.exceptions.HTTPError as errh:
        url = url_start + str(yearInp) + "/" + str(monDict[monInp]) + "/" + str(modInp) + url_mid[i] + str(dayCo) + url_end[j-1]
        try:
            r = requests.get(url,timeout=3)
            r.raise_for_status()
        except requests.exceptions.HTTPError as errh:
            print ("Http Error:",errh)
            missingDates.append(dayCo)
    except requests.exceptions.ConnectionError as errc:
        print ("Error Connecting:",errc)
    except requests.exceptions.Timeout as errt:
        print ("Timeout Error:",errt)
    except requests.exceptions.RequestException as err:
        print ("Oops: Something Else",err)
    fileName = 'UKR_RUS_WarStories' + str(datetime.date.today()) + '.txt'
    html_contents = r.text
    html_soup = BeautifulSoup(html_contents, 'html.parser')
    # Find all Stories from the Given page
    stories = html_soup.find_all('p', class_="dcr-iy9ec7")
    with open(fileName, 'a', encoding="utf-8") as f:
        f.write('Stories from '+ str(loopDate) +  ': ')
        for story in stories:
            f.write(story.get_text())
            f.write('\n')
    
    
    loopDate = loopDate + datetime.timedelta(days=1)
    dayCo += 1

print('Finished, here are the missing dates:')
for date in missingDates:
    print(date)