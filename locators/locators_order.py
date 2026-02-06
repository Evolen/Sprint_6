from selenium.webdriver.common.by import By

class LocatorsOrder:
    ORDER_BUTTON_HEADER = (By.XPATH, ".//button[@class='Button_Button__ra12g']")
    ORDER_BUTTON = (By.XPATH, ".//button[@class = 'Button_Button__ra12g Button_Middle__1CSJM']")
    NAME = (By.XPATH, ".//*[@placeholder = '* Имя']")
    SURNAME = (By.XPATH, ".//*[@placeholder = '* Фамилия']")
    ADDRESS = (By.XPATH, ".//*[@placeholder = '* Адрес: куда привезти заказ']")
    METRO = (By.XPATH, ".//*[@placeholder = '* Станция метро']")
    METRO_SOKOLNIKI = (By.XPATH, ".//*[text() ='Сокольники']")
    METRO_SOKOL = (By.XPATH, ".//*[text() ='Сокол']")
    PHONE_NUMBER = (By.XPATH, ".//*[@placeholder = '* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, ".//*[text() ='Далее']")
    DATE = (By.XPATH, ".//*[@placeholder = '* Когда привезти самокат']")
    DATE_ELEMENT_ONE = (By.XPATH, ".//*[@class = 'react-datepicker__day react-datepicker__day--002']")
    DATE_ELEMENT_TWO = (By.XPATH, ".//*[@class = 'react-datepicker__day react-datepicker__day--003']")

    RENTAL_PERIOD = (By.XPATH, ".//*[text() = '* Срок аренды']")
    RENTAL_PERIOD_ONE_DAY = (By.XPATH, ".//*[text() ='сутки']")
    RENTAL_PERIOD_THREE_DAY = (By.XPATH, ".//*[text() ='трое суток']")
    #COLOR = (By.CLASS_NAME, 'Order_Checkboxes__3lWSI')
    COLOR_BLACK = (By.ID, 'black')
    COLOR_GREY = (By.ID, 'grey')
    COMMENT = (By.XPATH, ".//*[@placeholder = 'Комментарий для курьера']")

    FINISH_ORDER_BUTTON = (By.XPATH, ".//*[@class = 'Button_Button__ra12g Button_Middle__1CSJM']")
    ORDER_CONFIRMATION = (By.XPATH, ".//*[text() ='Да']")
    CHECK_STATUS = (By.XPATH, ".//*[text() ='Посмотреть статус']")

    LOGO_SCOOTER = (By.CLASS_NAME,  "Header_LogoScooter__3lsAR")
    LOGO_YANDEX= (By.CLASS_NAME,  "Header_LogoYandex__3TSOI")

    LOGO = (By.CLASS_NAME, "Header_Logo__23yGT")
    DZEN = (By.XPATH,".//button[text() = 'Найти']" )
    