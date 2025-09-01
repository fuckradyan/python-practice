import asyncio
import aiohttp
import json
from typing import List


async def fetch_url(
    session: aiohttp.ClientSession, url: str, semaphore: asyncio.Semaphore
) -> dict:
    async with semaphore:
        try:
            async with session.get(url, timeout=10) as resp:
                return {"url": url, "status_code": resp.status}
        except Exception:
            return {"url": url, "status_code": 0}


async def fetch_urls(urls: List[str], file_path: str):
    semaphore = asyncio.Semaphore(5)
    async with aiohttp.ClientSession() as session:
        tasks = [fetch_url(session, url, semaphore) for url in urls]
        results = await asyncio.gather(*tasks)

    with open(file_path, "w", encoding="utf-8") as f:
        for result in results:
            f.write(json.dumps(result, ensure_ascii=False) + "\n")

    print(f"Results: {file_path}")


if __name__ == "__main__":
    urls = [
        "https://example.com",
        "https://httpbin.org/status/404",
        "https://nonexistent.url",
    ]
    asyncio.run(fetch_urls(urls, "./results.jsonl"))
