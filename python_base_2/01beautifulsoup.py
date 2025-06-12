import requests
from bs4 import BeautifulSoup


URL = "https://realpython.github.io/fake-jobs/"
page = requests.get(URL)

soup = BeautifulSoup(page.content, "html.parser")

# .find() is used to find some element on the html page...
results = soup.find(id="ResultsContainer")
# print(results.prettify())
# print(results)

# .find_all() on a Beautiful Soup object, which returns an iterable containing all the HTML for all the job listings displayed on that page.

job_elements = results.find_all("div", class_="card-content")
# for job_element in job_elements:
#     print(job_element, end="\n"*2)

# for job_element in job_elements:
#     title_element = job_element.find("h2", class_="title")
#     company_element = job_element.find("h3", class_="company")
#     location_element = job_element.find("p", class_="location")
#     # print(title_element)
#     # print(company_element)
#     # print(location_element)

#     # To extract text from any html element you can use .text 
#     print(title_element.text)
#     print(company_element.text)
#     print(location_element.text.strip(), end='\n\n')

# This is to find text in any html element, but it doesn't show any result because it searches for exact phrase...

# So as a solution u can use the lambda function...
# python_jobs = results.find_all("h2", string="Python") # this doesn't work :(

python_jobs = results.find_all("h2", string = lambda text: "python" in text.lower()) # It works :)

# print(len(python_jobs))
# print(python_jobs)

python_job_elements = [
    h2_element.parent.parent.parent for h2_element in python_jobs
]

for job_element in python_job_elements:
    # title_element = job_element.find("h2", class_="title")
    # company_element = job_element.find("h3", class_="company")
    # location_element = job_element.find("p", class_="location")
    # print(title_element.text.strip())
    # print(company_element.text.strip())
    # print(location_element.text.strip())
    # print()

      # -- snip --
    links = job_element.find_all("a")
    for link in links:
        link_url = link["href"]
        print(f"Apply here: {link_url}\n")
        # print(link.text.strip())
input()