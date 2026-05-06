import asyncio
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
load_dotenv(Path(__file__).resolve().parents[1] / ".env")


async def main() -> None:
    url = os.environ["DATABASE_URL"]
    engine = create_async_engine(url)
    async with engine.begin() as conn:
        await conn.execute(text("DELETE FROM products"))
        await conn.execute(
            text(
                "INSERT INTO products (title, price, count) VALUES "
                "(:t1, :p1, :c1), (:t2, :p2, :c2)"
            ),
            {
                "t1": "Widget",
                "p1": "9.99",
                "c1": 10,
                "t2": "Gadget",
                "p2": "19.50",
                "c2": 3,
            },
        )
    await engine.dispose()
    print("Inserted 2 products (title, price, count).")


if __name__ == "__main__":
    asyncio.run(main())
