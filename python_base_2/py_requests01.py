import requests
import json

response = requests.get('https://api.github.com')
r = response.content
# print(r)
rt = response.text
# print(rt)
rj = response.json()
rj_n = json.dumps(rj, indent=4)
# print(rj_n)
rh = response.headers['content-type']
print(rh)


# if response.status_code == 200:
#     print('Success!')
# elif response.status_code == 404:
#     print('Not Found.')

### [Check if link is valid...]
# from requests.exceptions import HTTPError

# for url in ['https://api.github.com', 'https://api.github.com/invalid']:
#     try:
#         response = requests.get(url)

#         # If the response was successful, no Exception will be raised
#         response.raise_for_status()
#     except HTTPError as http_err:
#         print(f'HTTP error occurred: {http_err}')  # Python 3.6
#     except Exception as err:
#         print(f'Other error occurred: {err}')  # Python 3.6
#     else:
#         print('Success!')