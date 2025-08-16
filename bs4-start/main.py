from  bs4 import BeautifulSoup
import requests

response = requests.get(url="https://appbrewery.github.io/news.ycombinator.com/")
yc_webpage = response.text

soup = BeautifulSoup(yc_webpage, "html.parser")
all_a_tags = soup.find_all(name="a", class_="storylink")
article_texts = []
article_links = []

for article in all_a_tags:
    article_text = article.getText()
    article_texts.append(article_text)
    article_link = article.get("href")
    article_links.append(article_link)

article_upvote = [int(score.getText().split()[0]) for score in (soup.find_all(name="span", class_="score"))]

# print(article_texts)
# print(article_links)
# print(article_upvote)

# highest = article_upvote[0]
#
# for article in article_upvote:
#     if highest < article:
#         highest = article
highest = max(article_upvote)

idx = article_upvote.index(highest)
print(f"The upvotes is given for {article_texts[idx]} having the link of {article_links[idx]} with {highest} votes.")



