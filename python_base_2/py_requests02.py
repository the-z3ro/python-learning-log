import requests

# params, parameters are used to pass query, they can be passed in the form of dictionary, list of tuples or binay
response = requests.get('https://api.github.com/search/repositories',params={'q': 'requests+language:python'})
print(response.content)
input()
'''
# params, in the form of list of tuples
requests.get('https://api.github.com/search/repositories',params=[('q', 'requests+language:python')])
# params in the form of binary
requests.get('https://api.github.com/search/repositories',params=b'q=requests+language:python')
'''