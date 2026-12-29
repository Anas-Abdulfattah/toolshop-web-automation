# Toolshop web automation

This is my graduation project for the course "Automation Web with Selenium and Python". It tests the [Toolshop](https://practicesoftwaretesting.com), a demo web shop made for practicing test automation. The tests open a real browser and use the shop like a customer would: they log in, look for tools, fill the cart and pay.

There are 17 tests in four files:

- `tests/test_login.py`: a valid login, three invalid ones and logging out
- `tests/test_products.py`: the product list, the next page, sorting by name and price, search, product details and a product that is out of stock
- `tests/test_cart.py`: adding one product, adding three of the same, the total of two products, changing the quantity and removing a product
- `tests/test_checkout.py`: one full purchase, from login to confirmation

Some tests run more than once with different data, so the report shows 23 results.

## Setup

You need Git, Python 3.10 or newer, and Chrome or Firefox. You don't have to install a browser driver, Selenium takes care of that.

```bash
git clone https://github.com/Anas-Abdulfattah/toolshop-web-automation.git
cd toolshop-web-automation
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

On macOS and Linux, use `source .venv/bin/activate` instead of the fourth line.

## Running the tests

This runs everything, two tests at a time:

```bash
pytest -n 2
```

If you only want a quick check, run the smoke suite. It has the 6 most important tests and takes about a minute:

```bash
pytest -m smoke -n 2
```

Other ways to choose what runs:

- `pytest -m regression -n 2` runs the regression suite, which is every test in the project
- `pytest -m p1` runs only the critical tests (`p2` is important, `p3` is minor)
- `pytest tests/test_cart.py` runs one file
- `pytest -k full_purchase` runs one test

You can add these options to any of the commands:

- `--browser firefox` uses Firefox instead of Chrome
- `--headless` hides the browser window
- `-s` shows the log in the console while the tests run, but not together with `-n`

### If the live site blocks you

The live site is protected by Cloudflare, and a test can get stuck on a page that says "Just a moment...". When that happens, you can start a copy of the shop on your own computer and test that one instead. You need Docker for it.

```bash
docker compose up -d --wait
pytest --env local -n 2
docker compose down -v
```

The last command stops the copy and deletes its data.

## Folder structure

```text
tests/                    the tests, there are no locators in here
pages/                    one class for each page, with its locators and actions
pages/base_page.py        waiting, clicking and typing, used by all the page classes
data/                     users, products, search terms, sort options and checkout data
config/settings.py        addresses, timeouts and window size
core/driver_factory.py    starts Chrome or Firefox
core/logger.py            writes the log
core/retry.py             tries an action again when the element went stale
core/screenshot.py        takes a picture when a test fails
core/data_reader.py       reads the JSON and CSV files
conftest.py               fixtures and command line options
pytest.ini                markers and report files
docker-compose.yml        the local copy of the shop, with docker/nginx.conf
.github/workflows/        the GitHub Actions run
```

When the shop changes and a locator stops working, the fix goes into the page class and the tests stay the same.

## Reports and logs

After a run, open `reports/report.html` in your browser. Failed tests have their screenshot right in the report, and the pictures are also saved in `reports/screenshots`. The same results are in `reports/junit.xml`, for tools that read that format.

Every click and everything that gets typed is written to `logs/main.log`, with passwords shown as `***`. With `-n 2` there are two files, `logs/gw0.log` and `logs/gw1.log`, one for each worker.

This is the report of a run where everything passed:

![Report with 23 passed tests](docs/images/report.png)

## GitHub Actions

Every push and every pull request starts the smoke tests on Chrome and on Firefox. When they're done, the reports and logs can be downloaded from the run as `results-chrome` and `results-firefox`, even if a test failed.

GitHub doesn't test the live site, because Cloudflare blocks automated browsers coming from there. It starts its own copy of the shop with the same `docker-compose.yml`.

![Green run on Chrome and Firefox](docs/images/github-actions.jpg)

## One flaky test and how it was fixed

Changing the quantity in the cart failed at random: 16 out of 20 tries in Chrome, but never in Firefox. The error was `ElementNotInteractableException` or `StaleElementReferenceException` while typing the new number. It happened because `clear()` empties the field, the shop saves that right away and draws the row again, and the test keeps typing into the old row. So `replace_number` in `BasePage` now deletes the old number with Backspace, types the new one and presses Tab, and the shop saves only once. After that, 20 out of 20 tries passed in both browsers, without any `time.sleep`.

## How I used AI

Claude has suggested, explained and worked things out for me. Here are three of my prompts:

- "give me suggestions to our project structure"
- "what the Docker folder should contain"
- "write the README file based on how we discussed and built the project"

