import undetected_chromedriver as uc
import time
import random
import sys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import math

def human_mouse_move(driver, element):
    """
    Simulate human-like mouse movement to element
    """
    action = ActionChains(driver)

    # Get element location
    location = element.location
    size = element.size

    # Target center of element with some randomness
    target_x = location['x'] + size['width'] / 2 + random.randint(-10, 10)
    target_y = location['y'] + size['height'] / 2 + random.randint(-10, 10)

    # Move with offset to simulate curve
    action.move_to_element_with_offset(element,
                                       random.randint(-20, 20),
                                       random.randint(-20, 20))
    action.pause(random.uniform(0.1, 0.3))
    action.move_to_element(element)
    action.perform()

def random_scroll(driver):
    """
    Perform random scrolling to mimic human behavior
    """
    # Scroll down in steps
    viewport_height = driver.execute_script("return window.innerHeight")
    total_height = driver.execute_script("return document.body.scrollHeight")

    current_position = 0
    while current_position < total_height / 2:
        scroll_amount = random.randint(100, 300)
        driver.execute_script(f"window.scrollBy(0, {scroll_amount});")
        current_position += scroll_amount
        time.sleep(random.uniform(0.1, 0.5))

    # Scroll back up a bit (humans do this)
    driver.execute_script(f"window.scrollBy(0, -{random.randint(50, 150)});")
    time.sleep(random.uniform(0.2, 0.5))

def scrape_url(url, wait_time=5):
    """
    Scrape a URL using undetected-chromedriver with patched Chrome binary
    """
    # Configure Chrome options (minimal config that works)
    options = uc.ChromeOptions()
    options.add_argument('--disable-blink-features=AutomationControlled')
    options.add_argument('--start-maximized')

    # undetected-chromedriver handles everything else automatically

    print(f"\n{'='*60}")
    print(f"Initializing patched Chrome (removing CDP signatures)...")
    print(f"{'='*60}\n")

    # Create driver with patched Chrome
    # undetected-chromedriver will automatically patch the binary
    driver = uc.Chrome(options=options, version_main=140)

    # Additional JavaScript to hide automation
    driver.execute_cdp_cmd('Page.addScriptToEvaluateOnNewDocument', {
        'source': '''
            Object.defineProperty(navigator, 'maxTouchPoints', {get: () => 1});
            Object.defineProperty(navigator, 'platform', {get: () => 'Linux x86_64'});

            // Hide Chrome headless
            Object.defineProperty(navigator, 'plugins', {
                get: () => [
                    {name: 'Chrome PDF Plugin'},
                    {name: 'Chrome PDF Viewer'},
                    {name: 'Native Client'}
                ]
            });

            // More realistic hardware
            Object.defineProperty(navigator, 'hardwareConcurrency', {get: () => 8});

            // Languages
            Object.defineProperty(navigator, 'languages', {
                get: () => ['en-US', 'en']
            });
        '''
    })

    try:
        print(f"Navigating to: {url}")
        driver.get(url)

        # Random delay after page load
        time.sleep(random.uniform(2, 4))

        print("Simulating human behavior...")

        # Random mouse movements
        for _ in range(random.randint(2, 4)):
            x = random.randint(100, 800)
            y = random.randint(100, 600)
            action = ActionChains(driver)
            action.move_by_offset(x, y).perform()
            time.sleep(random.uniform(0.1, 0.3))
            # Reset mouse position
            action = ActionChains(driver)
            action.move_by_offset(-x, -y).perform()

        # Scroll randomly
        random_scroll(driver)

        # Wait for dynamic content
        print(f"Waiting {wait_time} seconds for content to load...")
        time.sleep(wait_time)

        # Get page info
        print(f"\n{'='*60}")
        print(f"Page Title: {driver.title}")
        print(f"Current URL: {driver.current_url}")
        print(f"{'='*60}\n")

        # Get all links
        links = driver.find_elements(By.TAG_NAME, "a")
        print(f"Total Links Found: {len(links)}\n")

        if links[:10]:
            print("First 10 Links:")
            for i, link in enumerate(links[:10], 1):
                try:
                    text = link.text[:50] if link.text else '[No text]'
                    href = link.get_attribute('href')
                    print(f"{i}. {text} -> {href}")
                except:
                    pass

        # Get headings
        print(f"\n{'='*60}")
        print("Headings:")
        print(f"{'='*60}")
        for level in range(1, 7):
            headings = driver.find_elements(By.TAG_NAME, f"h{level}")
            if headings:
                print(f"\nH{level} ({len(headings)} found):")
                for heading in headings[:5]:
                    try:
                        print(f"  - {heading.text.strip()}")
                    except:
                        pass

        # Get page text
        body_text = driver.find_element(By.TAG_NAME, "body").text
        clean_text = ' '.join(body_text.split())

        print(f"\n{'='*60}")
        print("Page Text (first 500 characters):")
        print(f"{'='*60}")
        print(clean_text[:500] + "...\n")

        # Take screenshot
        screenshot_path = 'screenshot_stealth.png'
        driver.save_screenshot(screenshot_path)
        print(f"Screenshot saved to: {screenshot_path}\n")

        # Save page source
        with open('page_content_stealth.html', 'w', encoding='utf-8') as f:
            f.write(driver.page_source)
        print("HTML content saved to: page_content_stealth.html\n")

        print(f"{'='*60}")
        print("Full Page Text:")
        print(f"{'='*60}")
        print(body_text)

        # Keep browser open for inspection
        print("\n\nBrowser will stay open for 10 seconds for inspection...")
        time.sleep(10)

    except Exception as e:
        print(f"Error: {e}")
        driver.save_screenshot('error_screenshot_stealth.png')
        print("Error screenshot saved")

    finally:
        driver.quit()

def main():
    if len(sys.argv) > 1:
        url = sys.argv[1]
    else:
        url = input("Enter URL to scrape: ")

    # Add https:// if no protocol specified
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url

    # Optional: custom wait time
    wait_time = 5
    if len(sys.argv) > 2:
        try:
            wait_time = int(sys.argv[2])
        except ValueError:
            print("Invalid wait time, using default (5 seconds)")

    scrape_url(url, wait_time)

if __name__ == "__main__":
    main()
