from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import threading
from datetime import datetime

class Notifier:
    def __init__(self, phone_number, cooldown_seconds=5):
        self.phone_number = phone_number
        self.cooldown_seconds = cooldown_seconds
        self.last_alert_time = 0
        self.lock = threading.Lock()
        self.driver = None
        self.initialized = False

    def initialize_browser(self):
        """
        Initializes the browser and navigates to WhatsApp Web.
        User must scan QR code manually.
        """
        print("[BROWSER] Initializing Microsoft Edge browser...")
        options = webdriver.EdgeOptions()
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        
        # Use Edge directly (msedgedriver is bundled with Edge on Windows)
        self.driver = webdriver.Edge(options=options)
        
        # Navigate to WhatsApp Web
        self.driver.get("https://web.whatsapp.com/")
        print("[BROWSER] Please scan the QR code to log in to WhatsApp Web...")
        print("[BROWSER] Waiting for you to log in...")
        
        # Wait for the user to scan QR code and land on the chat page
        try:
            # Wait for the search box to appear (indicates successful login)
            WebDriverWait(self.driver, 60).until(
                EC.presence_of_element_located((By.XPATH, '//div[@contenteditable="true"][@data-tab="3"]'))
            )
            print("[BROWSER] Login successful! WhatsApp Web is ready.")
            
            # Navigate to the specific chat
            self._navigate_to_chat()
            self.initialized = True
            
        except Exception as e:
            print(f"[ERROR] Failed to initialize WhatsApp Web: {e}")
            if self.driver:
                self.driver.quit()
                self.driver = None

    def _navigate_to_chat(self):
        """
        Navigates to the target chat using the phone number.
        """
        try:
            print(f"[BROWSER] Navigating to chat with {self.phone_number}...")
            # Click on search box
            search_box = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.XPATH, '//div[@contenteditable="true"][@data-tab="3"]'))
            )
            search_box.click()
            time.sleep(0.5)
            
            # Type phone number
            search_box.send_keys(self.phone_number)
            time.sleep(1)
            
            # Click on the first result
            first_result = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.XPATH, '//div[@role="listitem"]'))
            )
            first_result.click()
            print("[BROWSER] Chat opened successfully.")
            
        except Exception as e:
            print(f"[ERROR] Failed to navigate to chat: {e}")

    def send_alert(self, object_name):
        """
        Sends a WhatsApp alert if the global cooldown period has passed.
        """
        if not self.initialized or not self.driver:
            print("[WARN] Browser not initialized. Skipping alert.")
            return
            
        current_time = time.time()
        
        with self.lock:
            if current_time - self.last_alert_time > self.cooldown_seconds:
                print(f"[ALERT] Dangerous object detected: {object_name}. Sending WhatsApp message...")
                self.last_alert_time = current_time
                
                # Run in a separate thread to not block the video feed
                threading.Thread(target=self._send_whatsapp, args=(object_name,)).start()

    def _send_whatsapp(self, object_name):
        try:
            message = f"WARNING: Dangerous object detected! Object: {object_name} at {datetime.now().strftime('%H:%M:%S')}"
            
            # Find the message input box
            input_box = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.XPATH, '//div[@contenteditable="true"][@data-tab="10"]'))
            )
            
            # Type the message
            input_box.click()
            input_box.send_keys(message)
            time.sleep(0.3)
            
            # Send the message (press Enter)
            input_box.send_keys(Keys.ENTER)
            print(f"[SUCCESS] Message sent for {object_name}")
            
        except Exception as e:
            print(f"[ERROR] Failed to send WhatsApp message: {e}")

    def cleanup(self):
        """
        Closes the browser when done.
        """
        if self.driver:
            print("[BROWSER] Closing browser...")
            self.driver.quit()
            self.driver = None
