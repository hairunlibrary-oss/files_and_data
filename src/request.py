import requests
import json

urls = {
"get": "https://httpbin.org/get?t=learn+python+programming",
"headers": "https://httpbin.org/headers",
"ip": "https://httpbin.org/ip",
"user-agent": "https://httpbin.org/user-agent",
"UUID": "https://httpbin.org/uuid",
"JSON": "https://httpbin.org/json",
}

url_post = 'https://httpbin.org/post'
mydata = dict(name = "hairun")

def get_content(title, url):
    resp = requests.get(url)
    print(title)
    print(resp.json())


resp = requests.post(url_post, mydata)
print("Data Post")
print(resp.json())