import asyncio
import time

async def fetch_embedding(text):
    print(f"Fetching embedding for: {text}")
    await asyncio.sleep(1)  # Simulate API call
    return [0.1, 0.2, 0.3]

async def main():
    # Run three embeddings concurrently (not sequentially)
    start = time.time()
    results = await asyncio.gather(
        fetch_embedding("hello"),
        fetch_embedding("world"),
        fetch_embedding("ai")
    )
    print(f"Total time: {time.time() - start:.2f}s")  # ~1s, not 3s!
    return results

asyncio.run(main())
