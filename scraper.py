import requests
from bs4 import BeautifulSoup
import sys

def scrape_url(url):
    """
    Scrape a given URL and extract basic information
    """
    try:
        # Send GET request to the URL
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        # Parse HTML content
        soup = BeautifulSoup(response.content, 'html.parser')

        # Extract basic information
        print(f"\n{'='*60}")
        print(f"URL: {url}")
        print(f"Status Code: {response.status_code}")
        print(f"{'='*60}\n")

        # Get page title
        title = soup.find('title')
        if title:
            print(f"Page Title: {title.get_text().strip()}\n")

        # Get all links
        links = soup.find_all('a', href=True)
        print(f"Total Links Found: {len(links)}\n")

        if links:
            print("First 10 Links:")
            for i, link in enumerate(links[:10], 1):
                href = link['href']
                text = link.get_text().strip() or '[No text]'
                print(f"{i}. {text[:50]} -> {href}")

        # Get all headings
        print(f"\n{'='*60}")
        print("Headings:")
        print(f"{'='*60}")
        for i in range(1, 7):
            headings = soup.find_all(f'h{i}')
            if headings:
                print(f"\nH{i} ({len(headings)} found):")
                for heading in headings[:5]:
                    print(f"  - {heading.get_text().strip()}")

        # Get page text (first 500 characters)
        text = soup.get_text()
        clean_text = ' '.join(text.split())
        print(f"\n{'='*60}")
        print("Page Text (first 500 characters):")
        print(f"{'='*60}")
        print(clean_text[:500] + "...\n")


        return True

    except requests.exceptions.RequestException as e:
        print(f"Error fetching URL: {e}")
        return False
    except Exception as e:
        print(f"Error processing page: {e}")
        return False

def main():
    if len(sys.argv) > 1:
        url = sys.argv[1]
    else:
        url = input("Enter URL to scrape: ")

    # Add https:// if no protocol specified
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url

    scrape_url(url)

if __name__ == "__main__":
    main()
