import time
import mysql.connector
from selenium import webdriver
from selenium.webdriver.common.by import By

def setup_database():
    config = {
        "host": "localhost",
        "user": "root",
        "password": ""
    }
    
    conn = mysql.connector.connect(**config)
    cursor = conn.cursor()
    
    cursor.execute("DROP DATABASE IF EXISTS db_test_cau3")
    cursor.execute("CREATE DATABASE db_test_cau3")
    cursor.execute("USE db_test_cau3")
    
    cursor.execute("""
        CREATE TABLE test_result (
            stt INTEGER PRIMARY KEY AUTO_INCREMENT,
            TuKhoa TEXT,
            Link TEXT
        )
    """)
    
    conn.commit()
    conn.close()

def save_to_mysql(data):
    config = {
        "host": "localhost",
        "user": "root",
        "password": "",
        "database": "db_test_cau3"
    }
    
    conn = mysql.connector.connect(**config)
    cursor = conn.cursor()
    
    sql = "INSERT INTO test_result (TuKhoa, Link) VALUES (%s, %s)"
    
    for item in data:
        cursor.execute(sql, (item[0], item[1]))
        
    conn.commit()
    conn.close()

def main():
    setup_database()
    
    driver = webdriver.Edge()
    driver.maximize_window()
    driver.get("https://www.demoblaze.com")
    time.sleep(5)
    
    keywords = ["Sony", "HTC", "Dell"]
    results_to_save = []
    
    product_elements = driver.find_elements(By.CLASS_NAME, "card-title")
    
    for key in keywords:
        found_link = "Không tìm thấy"
        
        for element in product_elements:
            if key.lower() in element.text.lower():
                try:
                    link_element = element.find_element(By.TAG_NAME, "a")
                    found_link = link_element.get_attribute("href")
                    break 
                except:
                    continue
        
        print(f"{key}: {found_link}")
        results_to_save.append([key, found_link])
    
    driver.quit()
    
    if results_to_save:
        save_to_mysql(results_to_save)

if __name__ == "__main__":
    main()