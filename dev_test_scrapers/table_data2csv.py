# table_data.py
import urllib3
from bs4 import BeautifulSoup
from datetime import datetime

#create instance to extract from website
http = urllib3.PoolManager()

# Declare a variable containing the URL is going to be scrapped 
URL = 'https://www.berlin.de/polizei/service/versammlungsbehoerde/versammlungen-aufzuege/'
#Extract the data from the website
r = http.request('GET', URL)
#create a map of the site into beautiful soup framework
soup = BeautifulSoup(r.data, 'html.parser')

filename = 'BER_Versaml_' + datetime.today().strftime('%Y_%m_%d') + ".csv"
with open(filename, 'w') as f:
	#First print out the column headings
	header = ','.join( [ item.get_text() for item in soup.select("table > thead > tr > th") ] )
	print(header)
	print(header, file=f)
	#Next print all the data rows
	for item in soup.select("table > tbody > tr"):
		row_data = '|'.join( [ item.get_text() for item in item.select("td") ] )
		print(row_data)
		print(row_data, file=f)