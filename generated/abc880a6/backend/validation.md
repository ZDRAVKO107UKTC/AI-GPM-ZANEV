## Валидация на входните данни и обработката на грешките

В този проект се използват различни техники за валидация на входните данни и обработка на грешки, за да осигурим сигурността и коректността на сайта. Описвам съществуващите процеси:

### 1. Валидация на формуларите

При създаване на форма за заявки за посещение (visit_requests) или добавяне на нова дейност в системата, всички полета се валидират след тяхното запълване. Валидацията е изпълнена с JavaScript код:

```javascript
// Функция за валидация на формата
function validateForm() {
    var name = document.forms["visit_request"]["name"].value;
    var email = document.forms["visit_request"]["email"].value;
    var phone = document.forms["visit_request"]["phone"].value;
    var message = document.forms["visit_request"]["message"].value;

    if (name == "" || email == "" || phone == "" || message == "") {
        alert("Всички полета са задължителни!");
        return false;
    }

    // Пример за валидация на имейла
    var atposition=email.indexOf("@");
    var dotposition=email.lastIndexOf(".");
    if (atposition<1 || dotposition<atposition+2 || dotposition+2>=email.length) {
        alert("Невалиден имейл адрес!");
        return false;
    }

    // Пример за валидация на телефонния номер
    if (!/^\d{10}$/.test(phone)) {
        alert("Телефонният номер трябва да е 10 цифри!");
        return false;
    }
}
```

### 2. Обработка на грешки

Ако валидацията не успее, се показва съобщение за грешка и формата не се изпраща:

```html
<form name="visit_request" action="/submit_visit_request" onsubmit="return validateForm()" method="post">
    <!-- Полета на формата -->
</form>
```

### 3. Валидация на входните данни при управление на съдържанието

Когато се редактират или добавят нови записи в базата данни (например, дейности, правила и галерия), се използва PHP код за валидация:

```php
<?php
// Пример за обработка на формуляра за добавяне на нова дейност
if ($_SERVER["REQUEST_METHOD"] == "POST") {
    $title = $_POST['title'];
    $age_group = $_POST['age_group'];
    $description = $_POST['description'];
    $date = $_POST['date'];
    $time = $_POST['time'];
    $location = $_POST['location'];

    // Валидация на входните данни
    if (empty($title) || empty($age_group) || empty($description) || empty($date) || empty($time) || empty($location)) {
        echo "Всички полета са задължителни!";
    } else {
        // Код за добавяне на запис в базата данни
    }
}
?>
```

### 4. Валидация при използване на CMS

Ако се използва CMS като Joomla или WordPress, всички входни данни са автоматично валидирани от системата. Също така CMS предоставя опции за конфигуриране на правила за валидация и обработка на грешки.

### 5. Визуализиране на грешките

При невалидно входнo данни се показват конкретни съобщения за грешка, които помагат на потребителите да коригират техните действия:

```html
<div id="error_message" style="color: red;"></div>
```

Със сигурността на валидацията и обработката на грешките, се гарантира, че входните данни в сайта "What to do in a kindergarden" са коректни и безопасни.
