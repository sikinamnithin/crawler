import asyncio
import sys
from playwright.async_api import async_playwright
from playwright_stealth import Stealth
import random
import math

user_agent = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"

async def human_mouse_move(page, start_x, start_y, end_x, end_y, steps=20):
    """
    Simulate human-like mouse movement with bezier curve
    """
    # Generate control points for bezier curve
    ctrl_x1 = start_x + random.randint(-100, 100)
    ctrl_y1 = start_y + random.randint(-100, 100)
    ctrl_x2 = end_x + random.randint(-100, 100)
    ctrl_y2 = end_y + random.randint(-100, 100)

    for i in range(steps):
        t = i / steps
        # Cubic bezier curve formula
        x = (1-t)**3 * start_x + 3*(1-t)**2*t * ctrl_x1 + 3*(1-t)*t**2 * ctrl_x2 + t**3 * end_x
        y = (1-t)**3 * start_y + 3*(1-t)**2*t * ctrl_y1 + 3*(1-t)*t**2 * ctrl_y2 + t**3 * end_y

        await page.mouse.move(x, y)
        await asyncio.sleep(random.uniform(0.001, 0.003))  # Human-like delay

    # Final position
    await page.mouse.move(end_x, end_y)

async def scrape_with_browser(url, wait_time=3):
    """
    Scrape a JS-heavy website using Playwright with anti-bot detection measures
    """
    async with async_playwright() as p:
        # Launch browser with anti-detection settings
        # Use real Chrome instead of Chromium for correct JA3 fingerprint
        browser = await p.chromium.launch(
            headless=False,  # Set to True for headless mode
            executable_path='/usr/bin/google-chrome-stable',  # Real Chrome = correct TLS/JA3
            args=[
                '--disable-blink-features=AutomationControlled',
                '--disable-dev-shm-usage',
                '--no-sandbox',
                '--disable-setuid-sandbox',
                '--disable-web-security',
                '--disable-features=IsolateOrigins,site-per-process',
                '--disable-infobars',
                '--disable-extensions',
                '--disable-popup-blocking',
                '--disable-notifications',
                '--disable-save-password-bubble'
            ]
        )

        # Create context with realistic browser fingerprint
        context = await browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36',
            locale='en-US',
            timezone_id='America/New_York',
            permissions=['geolocation'],
            geolocation={'longitude': -74.0060, 'latitude': 40.7128},
            extra_http_headers={
                'Accept-Language': 'en-US,en;q=0.9',
                'Accept-Encoding': 'gzip, deflate, br',
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
                'Connection': 'keep-alive',
                'Upgrade-Insecure-Requests': '1',
                'Sec-Fetch-Dest': 'document',
                'Sec-Fetch-Mode': 'navigate',
                'Sec-Fetch-Site': 'none',
                'Sec-Fetch-User': '?1'
            }
        )

        page = await context.new_page()

        # Apply playwright-stealth to hide automation
        stealth_config = Stealth()
        await stealth_config.apply_stealth_async(page)

        try:
            print(f"\n{'='*60}")
            print(f"Scraping: {url}")
            print(f"{'='*60}\n")

            # Navigate to the page
            print("Loading page...")
            response = await page.goto(url, wait_until='load', timeout=100000)

            print(f"Status Code: {response.status}\n")

            # Random delay to mimic human behavior
            await asyncio.sleep(random.uniform(1, 3))

            # Simulate human-like mouse movements
            print("Simulating human mouse movements...")
            viewport = page.viewport_size
            # Random mouse movements across the page
            for _ in range(random.randint(2, 4)):
                start_x = random.randint(100, viewport['width'] - 100)
                start_y = random.randint(100, viewport['height'] - 100)
                end_x = random.randint(100, viewport['width'] - 100)
                end_y = random.randint(100, viewport['height'] - 100)
                await human_mouse_move(page, start_x, start_y, end_x, end_y)
                await asyncio.sleep(random.uniform(0.1, 0.5))

            # Wait for dynamic content to load
            print(f"Waiting {wait_time} seconds for JavaScript to render...")
            await asyncio.sleep(wait_time)

            # Scroll to trigger lazy loading
            await page.evaluate("""
                window.scrollTo(0, document.body.scrollHeight / 2);
            """)
            await asyncio.sleep(1)
            await page.evaluate("""
                window.scrollTo(0, document.body.scrollHeight);
            """)
            await asyncio.sleep(1)

            # Get page title
            title = await page.title()
            print(f"Page Title: {title}\n")

            # Get all text content
            text_content = await page.evaluate("""
                () => document.body.innerText
            """)

            # Get all links
            links = await page.evaluate("""
                () => Array.from(document.querySelectorAll('a[href]')).map(a => ({
                    text: a.innerText.trim(),
                    href: a.href
                }))
            """)

            print(f"Total Links Found: {len(links)}\n")
            if links:
                print("First 10 Links:")
                for i, link in enumerate(links[:10], 1):
                    text = link['text'][:50] if link['text'] else '[No text]'
                    print(f"{i}. {text} -> {link['href']}")

            # Get all headings
            print(f"\n{'='*60}")
            print("Headings:")
            print(f"{'='*60}")
            for level in range(1, 7):
                headings = await page.query_selector_all(f'h{level}')
                if headings:
                    print(f"\nH{level} ({len(headings)} found):")
                    for heading in headings[:5]:
                        text = await heading.inner_text()
                        print(f"  - {text.strip()}")

            # Get rendered HTML
            html_content = await page.content()

            # Display text preview
            clean_text = ' '.join(text_content.split())
            print(f"\n{'='*60}")
            print("Page Text (first 500 characters):")
            print(f"{'='*60}")
            print(clean_text[:500] + "...\n")

            # Optional: Take a screenshot
            screenshot_path = 'screenshot.png'
            await page.screenshot(path=screenshot_path, full_page=True)
            print(f"Screenshot saved to: {screenshot_path}\n")

            # Optional: Save HTML content
            with open('page_content.html', 'w', encoding='utf-8') as f:
                f.write(html_content)
            print("HTML content saved to: page_content.html\n")

            print(f"{'='*60}")
            print("Full Page Text:")
            print(f"{'='*60}")
            print(text_content)

        except Exception as e:
            print(f"Error: {e}")
            # Take screenshot of error state
            await page.screenshot(path='error_screenshot.png')
            print("Error screenshot saved to: error_screenshot.png")

        finally:
            await browser.close()

def main():
    if len(sys.argv) > 1:
        url = sys.argv[1]
    else:
        url = input("Enter URL to scrape: ")

    # Add https:// if no protocol specified
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url

    # Optional: custom wait time
    wait_time = 3
    if len(sys.argv) > 2:
        try:
            wait_time = int(sys.argv[2])
        except ValueError:
            print("Invalid wait time, using default (3 seconds)")

    asyncio.run(scrape_with_browser(url, wait_time))

if __name__ == "__main__":
    main()
