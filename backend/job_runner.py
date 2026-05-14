import asyncio
import json
from playwright.async_api import async_playwright
from sqlalchemy import update
from models import Job
from websocket_manager import manager

semaphore = asyncio.Semaphore(2)


async def run_job(job_id: str, url: str, goal: str, db):
    browser = None

    try:
        await db.execute(
            update(Job)
            .where(Job.id == job_id)
            .values(status="running")
        )
        await db.commit()

        async with semaphore:
            async with async_playwright() as p:
                browser = await p.chromium.launch(headless=True)

                await manager.broadcast(job_id, {
                    "type": "browser.launched",
                    "message": "Browser launched"
                })

                page = await browser.new_page()

                await page.goto(url)

                await manager.broadcast(job_id, {
                    "type": "page.loaded",
                    "message": "Page loaded"
                })

                await page.screenshot(path="screenshot.png")

                titles = await page.locator(".product_pod h3 a").all_text_contents()

                await db.execute(
                    update(Job)
                    .where(Job.id == job_id)
                    .values(
                        status="completed",
                        result=json.dumps(titles),
                        screenshot="screenshot.png"
                    )
                )
                await db.commit()

                await manager.broadcast(job_id, {
                    "type": "job.completed",
                    "message": "Automation complete",
                    "data": titles
                })

    except Exception as e:
        await db.execute(
            update(Job)
            .where(Job.id == job_id)
            .values(
                status="failed",
                error=str(e)
            )
        )
        await db.commit()

    finally:
        if browser:
            await browser.close()