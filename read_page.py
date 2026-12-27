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
container = soup.select_one(
    "body > div > div > div > div.col-md-9 > div > div.row.xcblog-blog-list"
)

if container is None:
    raise RuntimeError("找不到文章列表")

# 从列表的直接子元素中取第一个文章卡片
first_item = next(
    (
        child for child in container.children
        if getattr(child, "name", None)
        and "xcblog-blog-item" in child.get("class", [])
    ),
    None,
)

if first_item is None:
    raise RuntimeError("文章列表中没有找到文章卡片")

# 在文章卡片的任意嵌套层级中找第一个链接
link = first_item.select_one("a.xcblog-blog-url[href]")

if link is None:
    raise RuntimeError("第一个文章卡片中没有找到链接")

print(link["href"])
