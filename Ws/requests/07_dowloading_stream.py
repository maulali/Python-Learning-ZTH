# import requests 


# url = "https://assets.mixkit.co/music/130/130.mp3"
# r = requests.get(url)

# fp = open("winrar.wav","wb")
# fp.write(r.content)
# fp.close()



import requests

url = "https://assets.mixkit.co/music/130/130.mp3"
r = requests.get(url,stream=True)
totalExpectedBytes = r.headers['Content-Length']
print(totalExpectedBytes)
bytesReceived = 0

with open("winrar.wav","wb") as f:
    for chunk in r.iter_content(chunk_size=128):
        print(f"{bytesReceived} received out of total : {totalExpectedBytes}")
        
        f.write(chunk)
        bytesReceived +=128