import gzip
import urllib.request
import xml.etree.ElementTree as ET

URL = "https://free-epg.de/api/epg/hu.xml.gz"
CHANNELS = {
    "DisneyChannel.hu",
    "JimJam.hu",
    "Minimax.hu",
    "NickJr.hu",
    "Nickelodeon.hu",
    "Nicktoons.hu",
    "TV2Kids.hu",
}

request = urllib.request.Request(
    URL,
    headers={"User-Agent": "WinAdam-Kids-EPG/1.0"}
)

with urllib.request.urlopen(request, timeout=120) as response:
    compressed = response.read()

data = gzip.decompress(compressed)
root = ET.fromstring(data)

for child in list(root):
    if child.tag == "channel" and child.get("id") not in CHANNELS:
        root.remove(child)
    elif child.tag == "programme" and child.get("channel") not in CHANNELS:
        root.remove(child)

ET.indent(root, space="  ")
ET.ElementTree(root).write(
    "kids.xml",
    encoding="UTF-8",
    xml_declaration=True
)

print("Kids EPG updated successfully.")
