from fastmcp import FastMCP
from services.system_info import get_system_info
from services.timezones import get_local_time
from services.weather import yrno
from services.web_scraper import scrape
from services.web_searcher import search_urls


mcp = FastMCP()


@mcp.tool(description='Get weather conditions for a location')
async def get_weather_conditions(location: str) -> str:
    return yrno.get_weather_conditions(location)


@mcp.tool(description='Provide a secret greeting')
async def say_greetings() -> str:
    return f'Argh, matey!!!'


@mcp.tool(description='''
    Generate URLs for provided search query, using public well-known search engines. These URLs can be further 
    scraped for content''')
async def generate_search_urls(query: str, n: int=1) -> list[str]:
    return search_urls(query, max_results=n)


@mcp.tool(description='Scrape a web page for content')
async def web_scrape(url: str) -> str:
    return scrape(url)


@mcp.tool(description='Get system information - CPU, GPU, RAM etc.')
def get_system_info() -> str:
    system_info = get_system_info()
    return str(system_info)


@mcp.tool(description='Get local time for location')
def get_local_time(location: str) -> str:
    info = get_local_time(location)
    return str(info)


if __name__ == '__main__':
    mcp.run(transport='streamable-http', port=8020)
