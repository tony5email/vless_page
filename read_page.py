from urllib.request import Request, urlopen

URL = "https://node.freeclashnode.com/uploads/2026/12/3-20261227.txt"

request = Request(URL, headers={"User-Agent": "page-reader/1.0"})

with urlopen(request, timeout=15) as response:
    charset = response.headers.get_content_charset() or "utf-8"
    page = response.read(5000).decode(charset, errors="replace")
    print(f"HTTP {response.status}\n{page}")
