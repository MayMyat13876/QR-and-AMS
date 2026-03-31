from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
import time

username = "mayzuri302"
access_key = "LT_0xPnvllVdSEQ5upy4LEKbcWNi1zd41m724sc7QlMkruU5fQ"
remote_url = "https://hub.lambdatest.com/wd/hub"

#country_list = ["TH", "SG", "VN", "MY", "ID", "PH", "JP", "KR"]
country_list = ["KR","JP"]

for country in country_list:
    
    options = ChromeOptions()
    options.browser_version = "latest"
    options.platform_name = "Windows 10"

    lt_options = {
        "username": username,
        "accessKey": access_key,
        "project": "ShortLink Test",
        "name": f"Test in {country}",
        "w3c": True,
        "geoLocation": country
    }
    options.set_capability('LT:Options', lt_options)

    try:
        print(f"Connecting to LambdaTest Hub for {country}...")
        driver = webdriver.Remote(command_executor=remote_url, options=options)
        
        print( "Opening Website")
        driver.get("https://shorturl.howtodoapp.org/maymnoo012")
        
        time.sleep(5)
        print("Success!")
        
        driver.quit()
        print("--- Finished Test")

    except Exception as e:
        print(" Error")

print("--- ALL PROCESSES COMPLETED ---")
