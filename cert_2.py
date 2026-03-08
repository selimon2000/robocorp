from robocorp.tasks import task
from robocorp import browser
from RPA.HTTP import HTTP
from RPA.Excel.Files import Files
from RPA.PDF import PDF
from RPA.Archive import Archive


@task
def order_robots_from_RobotSpareBin():
    """
    Orders robots from RobotSpareBin Industries Inc.
    Saves the order HTML receipt as a PDF file.
    Saves the screenshot of the ordered robot.
    Embeds the screenshot of the robot to the PDF receipt.
    Creates ZIP archive of the receipts and the images.
    """

    browser.configure(
        # slowmo=500,
        headless=False
    )

    open_the_intranet_website()
    close_annoying_modal()
    fill_the_form(get_orders())


def open_the_intranet_website():
    """Navigates to the given URL"""
    browser.goto("https://robotsparebinindustries.com/#/robot-order")


def get_orders():
    http = HTTP()
    http.download(url="https://robotsparebinindustries.com/orders.csv", overwrite=True)
    
    from RPA.Tables import Tables
    library = Tables()
    orders = library.read_table_from_csv(
        "orders.csv", columns=["Order number",
                               "Head",
                               "Body",
                               "Legs",
                               "Address"]
    )

    return orders


def close_annoying_modal():
    page = browser.page()
    page.click("text=Ok")


def fill_the_form(table):
    page = browser.page()

    # Speeding up process by utilising locators
    model_name = [  " ", # ignore this - just an optimisation technique
                    "Roll-a-thor ",
                    "Peanut crusher ",
                    "D.A.V.E ",
                    "Andy Roid ",
                    "Spanner mate ",
                    "Drillbit 2000 "]
    
    head_locator = page.locator("#head")
    body_locator_arr = []
    print(len(model_name))
    for i in range(len(model_name)):
        body_locator_arr.append(page.locator(f"#id-body-{i}"))
        print(i)

    legs_locator = page.locator("[placeholder='Enter the part number for the legs']")
    ships_locator = page.locator("#address")
    order_locator = page.locator("#order")
    error_locator = page.locator(".alert-danger")

    for row in table:
        page = browser.page()
        # Fill Heaad
        # head_locator.select_option("#" + model_name[int(row["Head"])] + " head")
        # head_locator.select_option(label=model_name[int(row["Head"])] + "head")
        head_locator.select_option(str(row["Head"]))
        # Fill Body
        body_locator_arr[int(row["Body"])].click()
        # Input No. Legs
        legs_locator.fill(row["Legs"])
        # Input Shipping Address
        ships_locator.fill(row["Address"])
        # click order whilst checking for errors
        while True:
            order_locator.click()
            if not error_locator.count():
                break
        page = browser.page()

        order_number = page.locator("#receipt p").nth(0).inner_text()
        print(f"Order number:{order_number}")

        # Print receipts

        pdf_file = store_receipt_as_pdf(order_number)
        screenshot = screenshot_robot(order_number)
        embed_screenshot_to_receipt(screenshot, pdf_file)

        page.click("#order-another")

        page = browser.page()
        # close message box
        close_annoying_modal()


def store_receipt_as_pdf(order_num):
    """Export the data to a pdf file"""
    page = browser.page()
    sales_results_html = page.locator("#receipt").inner_html()
    pdf = PDF()
    path = f"output/{order_num}.pdf"
    pdf.html_to_pdf(sales_results_html, path)
    return path


def screenshot_robot(order_num):
    page = browser.page()
    path = f"output/images/robot_{order_num}.png"
    page.locator("#robot-preview-image").screenshot(path=path)
    return path


def embed_screenshot_to_receipt(screenshot_pth, pdf_file_pth):
    pdf = PDF()
    pdf.add_watermark_image_to_pdf(image_path=screenshot_pth, 
                                   source_path=pdf_file_pth, 
                                   output_path=pdf_file_pth)


def archive_receipts():
    archive = Archive()
    archive.archive_folder_with_zip(
        folder="output/receipts",
        archive_name="output/receipts.zip"
    )