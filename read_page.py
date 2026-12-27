from urllib.request import Request, urlopen
from bs4 import BeautifulSoup

URL = "https://v2raynode.github.io/"
TARGET_HREF = "/newly-discovered-nodes/index.html?date=2026-12-27"
CONTAINER_SELECTOR = (
    "body > div > div > div > div.col-md-9 > div > div.row.xcblog-blog-list"
)

request = Request(URL, headers={"User-Agent": "Mozilla/5.0"})

with urlopen(request, timeout=20) as response:
    html = response.read()

soup = BeautifulSoup(html, "html.parser")
container = soup.select_one(CONTAINER_SELECTOR)

if container is None:
    raise RuntimeError(f"找不到指定容器：{CONTAINER_SELECTOR}")

first_item = next(
    (child for child in container.children if getattr(child, "name", None)),
    None,
)

if first_item is None:
    raise RuntimeError("容器中没有找到第一个元素")

link = first_item.find("a", href=TARGET_HREF)

if link is None:
    raise RuntimeError(f"第一个元素中找不到目标链接：{TARGET_HREF}")

print(link["href"])
