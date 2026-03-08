from robocorp.tasks import task
from robocorp import browser
from RPA.HTTP import HTTP
from RPA.Excel.Files import Files
from RPA.PDF import PDF


@task
def robot_spare_bin_python():
    """Insert the sales data for the week and export it as a PDF"""
    browser.configure(
        # slowmo=25,
        headless=True
    )

    open_the_intranet_website()
    login()
    download_excel_file()
    fill_form_with_excel_data()
    collect_results()
    export_as_pdf()
    log_out()


def open_the_intranet_website():
    """Navigates to the given URL"""
    browser.goto("https://robotsparebinindustries.com/")
    # Good to know but don't run this: way too laggy
    # browser.page().wait_for_load_state("networkidle")


def login():
    """Fills in the login form and clicks the 'Log in' button"""
    page = browser.page()
    page.fill("#username", "maria")
    page.fill("#password", "thoushallnotpass")
    # page.click("button:text('Log in')")
    page.click("text=Log in")


def fill_form_with_excel_data():
    """Read data from excel and fill in the sales form"""
    excel = Files()
    excel.open_workbook("SalesData.xlsx")
    worksheet = excel.read_worksheet_as_table("data", header=True)
    excel.close_workbook()

    page = browser.page()
    page.wait_for_selector("#firstname", state="visible")
    firstname = page.locator("#firstname")
    lastname = page.locator("#lastname")
    salestarget = page.locator("#salestarget")
    salesresult = page.locator("#salesresult")
    submit = page.locator("text=Submit")
    for worker in worksheet: # worker is the row pretty much
        fill_and_submit_sales_form(worker, firstname, lastname, salestarget, salesresult, submit)


def download_excel_file():
    """Downloads excel file from the given URL"""
    http = HTTP()
    http.download(url="https://robotsparebinindustries.com/SalesData.xlsx", overwrite=True)


def fill_and_submit_sales_form(worker, firstname, lastname, salestarget, salesresult, submit):
    """Fills in the sales data and clicks the 'Submit' button"""
    firstname.fill(worker["First Name"], force=True, no_wait_after=True)
    lastname.fill(worker["Last Name"], force=True, no_wait_after=True)
    salestarget.select_option(str(worker["Sales Target"]), force=True, no_wait_after=True)
    salesresult.fill(str(worker["Sales"]), force=True, no_wait_after=True)
    submit.click(force=True, no_wait_after=True)
    

def collect_results():
    page = browser.page()
    page.screenshot(path="output/sales_summary.png", full_page=True)


def log_out():
    """Presses the 'Log out' button"""
    page = browser.page()  
    page.click("text=Log out")


def export_as_pdf():
    """Export the data to a pdf file"""
    page = browser.page()
    sales_results_html = page.locator("#sales-results").inner_html()
    pdf = PDF()
    pdf.html_to_pdf(sales_results_html, "output/sales_results.pdf")