import urllib.parse
url=input("enter the url:")
parsedurl=urllib.parse.urlparse(url)
def detect_found_keywords(url):
   suspicious_keywords=["login","signin","verify","verification","account","secure","update","password","reset","banking","bank","wallet","payment","confirm","authenticate","credential","suspend","unlock","webscr","recover"]
   found_keywords=[]
   url=url.lower()
   for keyword in suspicious_keywords:
    if keyword in url:
     found_keywords.append(keyword)
   if found_keywords:
    print("the suspicious keywords found are :",found_keywords)
   else:
    print("no suspicious words found")
   return found_keywords
def detect_excessive_subdomains(url):
  parseurl=urllib.parse.urlparse(url)
  hostname=parseurl.hostname
  if hostname is None:
      return False
  parts=hostname.split(".")
  subdomains=len(parts)-2
  if subdomains>3:
    return True
  else:
    return False
print("excessive subdomains are:",detect_excessive_subdomains(url))
def detect_url_length(url):
  if len(url)>=50:
    score=75
  elif len(url)>=30:
    score=50
  elif len(url)>=20:
    score=30
  else:
    score=10
  return score
print("the url length is :",detect_url_length(url))
def detect_suspicious_characters(url):
  suspicious_characters=["@",".."]
  found_characters=[]
  for characters in suspicious_characters:
    if characters in url:
      found_characters.append(characters)
  return found_characters
result = detect_suspicious_characters(url)
print("Suspicious characters:", result)
def calculate_risk_score(found_keywords,excessive_subdomains,url_length,result):
  risk_score=0
  for keyword in found_keywords:
   risk_score+=5
  if excessive_subdomains==True:
    risk_score+=20
  risk_score += url_length
  for characters in result:
    risk_score+=10
  return risk_score
found=detect_found_keywords(url)
excessive=detect_excessive_subdomains(url)
length_score=detect_url_length(url)
result=detect_suspicious_characters(url)
risk=calculate_risk_score(found,excessive,length_score,result)
overall_score=risk
print("the score is:",overall_score)
if overall_score>=100:
  print("ALERT!!! url is dangerous")
elif overall_score>=80:
  print("url is suspicious")
elif overall_score>=60:
  print("alert")
else:
  print("not suspicious")