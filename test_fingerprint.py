import undetected_chromedriver as uc
import time

def test_ja3_fingerprint():
    """
    Test if our scraper has correct JA3/TLS fingerprint
    by visiting a fingerprint testing site
    """
    options = uc.ChromeOptions()
    options.add_argument('--disable-blink-features=AutomationControlled')
    options.add_argument('--start-maximized')

    print("Launching patched Chrome...")
    driver = uc.Chrome(options=options, version_main=140)

    try:
        # Visit TLS fingerprint testing sites
        print("\nTesting TLS/JA3 Fingerprint...")
        print("="*60)

        # Test 1: TLS Fingerprint test
        print("\n1. Visiting tls.browserleaks.com...")
        driver.get("https://tls.browserleaks.com/json")
        time.sleep(3)

        body_text = driver.find_element("tag name", "body").text
        print("TLS Info:")
        print(body_text[:500])

        # Test 2: General browser fingerprint
        print("\n\n2. Visiting browserleaks.com/javascript...")
        driver.get("https://browserleaks.com/javascript")
        time.sleep(5)

        # Check for automation detection
        page_source = driver.page_source
        if 'automation' in page_source.lower() or 'webdriver' in page_source.lower():
            print("⚠️ Automation detected in source!")
        else:
            print("✅ No obvious automation detection")

        # Test 3: Check CDP detection
        print("\n\n3. Checking for CDP markers...")
        cdc_check = driver.execute_script("""
            // Check for CDP variables
            let cdcVars = Object.keys(window).filter(k => k.includes('cdc_'));

            return {
                cdcVariables: cdcVars,
                webdriver: navigator.webdriver,
                chromeRuntime: typeof window.chrome?.runtime,
                plugins: navigator.plugins.length
            };
        """)

        print("CDP Detection Results:")
        print(f"  - CDC Variables found: {cdc_check['cdcVariables']}")
        print(f"  - navigator.webdriver: {cdc_check['webdriver']}")
        print(f"  - chrome.runtime exists: {cdc_check['chromeRuntime'] != 'undefined'}")
        print(f"  - Plugins count: {cdc_check['plugins']}")

        if len(cdc_check['cdcVariables']) == 0 and not cdc_check['webdriver']:
            print("\n✅ CDP signatures successfully hidden!")
        else:
            print("\n⚠️ Some CDP signatures still visible")

        # Test 4: Visit a strict site check
        print("\n\n4. Visiting bot detection test site...")
        driver.get("https://bot.sannysoft.com/")
        time.sleep(5)

        # Take screenshot
        driver.save_screenshot('fingerprint_test.png')
        print("\nScreenshot saved to: fingerprint_test.png")
        print("Check the screenshot to see detection results!")

        print("\n\nKeeping browser open for 15 seconds for manual inspection...")
        time.sleep(15)

    except Exception as e:
        print(f"Error: {e}")
        driver.save_screenshot('fingerprint_error.png')

    finally:
        driver.quit()

if __name__ == "__main__":
    test_ja3_fingerprint()
