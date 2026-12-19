import pytest

# подготовка данных
@pytest.fixture()
def user_data():
    return {"username": "test_user", "email": "test@example.com"}

def test_user_email(user_data):
    assert user_data["email"] == "test@example.com"

def test_user_username(user_data):
    assert user_data["username"] == "test_user"


# инициализация ресурсов
@pytest.fixture
def chromium():
    browser = new_chromium() # Открываем новое окно браузера
    yield browser
    browser.close()  # Закрываем окно браузера (teardown)

def test_user_can_login(chromium): # Внутри автотеста уже работает с готовым объектом браузера
    chromium.goto("http://localhost:7000/login")

# фоновые действия
@pytest.fixture(autouse=True)
def send_analytics_data():
    print("Данная фикстура будет запущена автоматически перед каждым автотестом")


def test_1():  # При этом такую фикстуру не нужно передавать в тест
    pass

def test_2():
    pass

def test_3():
    pass

# levels
@pytest.fixture(scope="function")
def function_browser():
    print("Данная фикстура будет запущена на каждый автотест")

@pytest.fixture(scope="class")
def class_browser():
    print("Данная фикстура будет запущена на каждый тестовый класс")

@pytest.fixture(scope="module")
def module_browser():
    print("Данная фикстура будет запущена на каждый модуль python")

@pytest.fixture(scope="session")
def session_browser():
    print("Данная фикстура будет запущена один раз на всю тестовую сессию")

# yield для очистки данных
@pytest.fixture
def setup_and_teardown():
    # Подготовка — данный код будет выполнен до начала автотеста
    resource = "some resource"
    yield resource # Выполняется автотест
    # Очистка — данный код будет выполнен после завершения автотеста
    print("Teardown: освобождение ресурса")

# setup and teardown

@pytest.fixture
def setup_teardown():
    # Это часть Setup — код, который выполняется перед тестом
    print("Setup: Инициализация данных или окружения")
    test_data = {"user": "testuser", "password": "testpass"}

    # Это часть Teardown — код, который выполняется после теста
    yield test_data  # Здесь возвращаем данные для теста

    print("Teardown: Очистка данных или окружения")
    # Здесь можно закрыть соединения, удалить временные файлы и т.д.
    # Например, удалить созданные записи в базе данных, если таковые были.

def test_login(setup_teardown):
    # Здесь setup_teardown будет содержать возвращённые данные из фикстуры
    assert setup_teardown["user"] == "testuser"
    assert setup_teardown["password"] == "testpass"

# с зависимостями

#@pytest.fixture
#def playwright(): # Инициализируем фикстуру playwright
#    return new_playwright()

#@pytest.fixture
#def chromium(playwright): # Передаем фикстуру playwright
#   return playwright.chromium.launch()

#def test_user_can_login(chromium):
#    chromium.goto("http://localhost:7000/login")