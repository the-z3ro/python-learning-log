import requests
import os

# ----------------------------------------Basics of requests library----------------------------------------
r = requests.get('https://xkcd.com/353/')

# tells you if the server is running
print(r)

# dir(r), tells us the attributes that we can access within this response object
print(dir(r))

# To see a more detailed explanation of and object's attributes and methods, then use help(r)
print(help(r))

# To get the content of the page in text
print(r.text)

# r.content is used to get the content of the response in bytes

# Downloading the image using requests...
r_img = requests.get('https://imgs.xkcd.com/comics/python.png')
print(r_img.content)

with open('comic.png', 'wb') as f:
    f.write(r_img.content)
    print("done")

os.startfile('comic.png')

# To check status of a website 

print(r.status_code)

# To check if it's just running

print(r.ok)

# we can check headers for some information of the website
print(r.headers)



# ----------------------------------------Advanced use of requests library----------------------------------------

''' we use the site httpbin.org for learning practical use of requests library, and that site is developed itself by the developer of requests library'''

# r1 = requests.get('https://httpbin.org/get?page=2&count=25')
# instead of this we can write...

payload = {'page':2, 'count': 25}

r1 = requests.get('https://httpbin.org/get', params=payload)

# To check if it created correct url for us we can try r1.url
print(r1.url)
# print(r1.text)

# Using requests.post

payload = {'username':'corey', 'password':'testing'}
r2 = requests.post('https://httpbin.org/post', data=payload) 
# print(r2.text)
r_dict = r2.json()
print(r_dict['form'])

# basic authentication
r3 = requests.get('https://httpbin.org/basic-auth/corey/testing', auth=('corey', 'testing'))
print(r3.text)

# working with timeout...
r4 = requests.get('https://httpbin.org/delay/1', timeout=30)

print(r4)
