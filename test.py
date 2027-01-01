import randominfo
person = randominfo.Person()
print(person.full_name, person.gender, person.country, person.address)

"""
1st run: ModuleNotFoundError: No module named 'pytz'
Fix:
1. run command: python -m pip install pytz
2. run command: python -m pip show pytz
"""
"""
2nd run: ModuleNotFoundError: No module named 'PIL'
Fix: 
1. run command: python -m pip install Pillow
2. run command: python -m pip show Pillow
3. run command: python -c "from PIL import Image; print('Pillow works!')"
"""
"""
3rd run: IndexError: Cannot choose from an empty sequence
Fix:
1. open randominfo-master/randominfo/__init__.py
2. Find the function > def get_address()

def get_address():
	full_addr = []
	addrParam = ['street', 'landmark', 'area', 'city', 'state', 'country', 'pincode']
	for i in range(5,12):
		addrFile = csv.reader(open(full_path('data.csv'), 'r'))
		allAddrs = []
		for addr in addrFile:
			try:
				if addr[i] != '':
					allAddrs.append(addr[i])
			except:
				pass
		full_addr.append(choice(allAddrs))
	full_addr = dict(zip(addrParam, full_addr))
	return full_addr

3. Observe data.csv file structure.
4. Update code in function > def get_address() > range according to data.csv file:

	for i in range(4,10):
	
5. Update code in function > def get_address() > remove 'country' in addrParam:
- in data.csv file there is no 'country' column
- 'country' parameter is related to another function > def get_country(), and there are 
questions to this function too (country = data[3], if data[12] != ''), it is not clear if 'country'
column is missing in data.csv file or it should be another csv file for countries

    addrParam = ['street', 'landmark', 'area', 'city', 'state', 'pincode']

"""