import asyncio
import aiohttp
import json
from asyncio import Semaphore
from typing import List


async def fetch_url(
    session: aiohttp.ClientSession, url: str, semaphore: Semaphore
) -> dict:
    async with semaphore:
        try:
            async with session.get(
                url, timeout=aiohttp.ClientTimeout(total=120)
            ) as resp:
                if resp.status == 200:
                    data = await resp.json(content_type=None)
                    return {"url": url, "content": data}
                else:
                    return {"url": url, "content": None}
        except Exception:
            return {"url": url, "content": None}


async def fetch_urls(input_file: str, output_file: str):
    semaphore = Semaphore(5)

    with open(input_file, "r", encoding="utf-8") as f:
        urls = [line.strip() for line in f if line.strip()]

    async with aiohttp.ClientSession() as session:
        tasks = [fetch_url(session, url, semaphore) for url in urls]

        for future in asyncio.as_completed(tasks):
            result = await future

            with open(output_file, "a", encoding="utf-8") as out_f:
                out_f.write(json.dumps(result, ensure_ascii=False) + "\n")

    print(f"Results: {output_file}")


if __name__ == "__main__":
    asyncio.run(fetch_urls("urls.txt", "results.jsonl"))
