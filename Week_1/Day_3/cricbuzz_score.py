# Import Playwright's synchronous API for browser automation
from playwright.sync_api import sync_playwright

# Define the Cricbuzz website URL
URL = "https://www.cricbuzz.com/"

# CSS selector used to locate cricket match cards
SCORE_SELECTOR = "div.shadow-sm.rounded-md.overflow-hidden"


# Define a function to extract cricket scores
# headless_mode=False opens the browser visibly
# headless_mode=True runs the browser in the background
def get_score(headless_mode=False):

    # Initialize Playwright
    with sync_playwright() as p:

        # Launch Chromium browser based on the headless_mode value
        browser = p.chromium.launch(channel="chrome", headless=headless_mode)

        try:
            # Create a new browser page
            page = browser.new_page()

            # Navigate to Cricbuzz
            # domcontentloaded waits until the HTML document is loaded
            # timeout=30000 sets a maximum navigation wait of 30 seconds
            page.goto(URL, wait_until="domcontentloaded", timeout=30000)

            # website access denied for headless = True
            if "Access Denied" in page.title():
                print("[ERROR]: Cricbuzz denied browser access.")

                page.screenshot(
                    path="access_denied.png",
                    full_page=True
                )

                return

            # Create a locator for all elements matching the CSS selector
            score_element = page.locator(SCORE_SELECTOR)

            # Wait until the first matching cricket card becomes visible
            # timeout=30000 means wait a maximum of 30 seconds
            score_element.first.wait_for(
                state="visible",
                timeout=30000
            )

            total_matches = score_element.count()
            print("Total matches:", total_matches)

            # Loop through all matching cricket cards
            # range(total_matches) generates indexes from 0 to total_matches - 1
            for i in range(total_matches):

                match = score_element.nth(i)

                # Extract the title attribute as the match name
                match_name = match.locator("a[title]").first.get_attribute("title")

                # Extract the visible text from the first matching anchor tag
                match_text = match.locator("a[title]").first.inner_text()

                # Print the match details
                print("\nMatch:", match_name)
                print(match_text)
                print("===================")

            # Capture a screenshot of the entire webpage
            page.screenshot(
                path="cricket_score.png",
                full_page=True
            )

            # Display a confirmation message after saving the screenshot
            print("Screenshot saved as cricket_score.png")
        except Exception as e:
            print(f"[ERROR]: {e}")
        finally:
            # Close the browser even if an error occurs
            browser.close()


# Execute the function only when this file is run directly
# Prevent automatic execution when imported into another Python file
if __name__ == "__main__":
    get_score(headless_mode=False)
