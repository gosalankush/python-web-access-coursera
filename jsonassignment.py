import json
import urllib.request
import ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

url = input("Enter location: ")
if len(url) < 1:
  url = "http://py4e-data.dr-chuck.net/comments_2465192.json"

connection = urllib.request.urlopen(url, context = ctx)
data = connection.read().decode()
print("Retrieved", len(data), "characters")

try: 
  js = json.loads(data)
except: 
  js = None

if not js or 'comments' not in js:
  print("Failure Retrieving json")
  exit()

total_sum = 0
count = 0

for item in js['comments']:
  total_sum += int(item["count"])
  count += 1

print("Count", count)
print("Sum", total_sum)