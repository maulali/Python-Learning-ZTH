import requests

url = "https://assets.mixkit.co/active_storage.sfx/213/213.wav"
r = requests.get(url)

fp = open("winrar.wav","wb")
fp.write(r.content)

fp.close()