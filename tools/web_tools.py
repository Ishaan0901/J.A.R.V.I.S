from ddgs import DDGS
from langchain_core.tools import tool
from bs4 import BeautifulSoup
import requests


@tool
def web_search_tool(query:str):
    '''Search the web for current or external information and return up to 5 results, each with a title, url and short snippet.'''

    output=[]

    try:
        result=DDGS().text(
            query,
            max_results=5
        )

        for r in result:
            title=r['title']
            url=r['href']
            content=r['body']

            output.append({
                'title':title ,
                'url':url ,
                'snippet':content[:200]
                })
        if output:
            return output
        else:
            return {"error": "No results found"}
    except Exception as e:
        return {'error':f'unable to find the content... reason : {e}'}


@tool
def fetch_page_tool(url:str):
    '''Download a web page from an http or https url and return its main text, trimmed to about 3000 characters.'''

    if not url.startswith(("http://", "https://")):
        return {"error": "Only http and https URLs are allowed"}

    try:
        headers = {"User-Agent": "JARVIS-Assistant/0.1 (personal project)"}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        soup=BeautifulSoup(response.content, 'html.parser')
        for tag in soup.find_all(["script", "style", "nav", "header", "footer", "aside"]):
            tag.decompose()

        text=soup.get_text(separator=" ",strip=True)

        return {'url':url,
                'text':text[:3000]}


    except Exception as e:
        return {'error':f"error occurred: {e}"}


WEB_TOOLS = [web_search_tool , fetch_page_tool]


if __name__=='__main__':
    search_result=fetch_page_tool.invoke({'url':'http://nonexistent.invalid'})
    print(search_result)
