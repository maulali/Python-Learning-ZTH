import requests

from PIL import Image
from io import BytesIO

r = requests.get("https://www.google.com/search?q=car+img&oq=car+img&gs_lcrp=EgRlZGdlKgYIABBFGDkyBggAEEUYOTIOCAEQABgKGAsYsQMYgAQyCwgCEAAYChgLGIAEMgsIAxAAGAoYCxiABDILCAQQABgKGAsYgAQyCwgFEAAYChgLGIAEMgsIBhAAGAoYCxiABDILCAcQABgKGAsYgAQyCwgIEAAYChgLGIAEMggICRDpBxj8VdIBCDMxOTJqMGo3qAIAsAIA&sourceid=chrome&source=chrome.ob&ie=UTF-8#sv=CAMSaRowKg5YRzdZR3NUV0xKeHRQTTIOWEc3WUdzVFdMSnh0UE06DlRMaS1jYXZvZGlRdUJNIAQqLwobX2xGZ1NhNnpjQThleWh2Y1Byc1cxNlFvXzc0Eg5YRzdZR3NUV0xKeHRQTRgAMAFQBRgHIM7sv8cJSggQAhgBIAIoAQ")
i = Image.open(BytesIO(r.content))
fp=open("img.jpg",'wb')

i.save(fp)
fp.close()