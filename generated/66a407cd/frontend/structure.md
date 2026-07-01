```markdown
# Семантична HTML структура и markup конвенции за KinderGarden Website

## Домашна страница (index.html)
```html
<!DOCTYPE html>
<html lang="bg">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>KinderGarden</title>
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <header>
        <nav>
            <!-- Меню с линкове към домашна страница, описание на услугите, галерия и блог -->
        </nav>
    </header>

    <main>
        <section id="hero">
            <h1>Добре дошли в KinderGarden</h1>
            <p>Наслаждете се от нашия модерен и безопасен окойце за детето!</p>
            <a href="#signup" class="button primary">Записвам се</a>
        </section>

        <section id="services">
            <h2>Наши услуги</h2>
            <!-- Кратко описание на различните услуги -->
            <div class="service">
                <h3>Редовни класове</h3>
                <p>...</p>
            </div>
            <div class="service">
                <h3>Индивидуално обучение</h3>
                <p>...</p>
            </div>
        </section>

        <section id="gallery">
            <h2>Галерия</h2>
            <!-- Снимки на ученици и сграда -->
            <img src="images/child1.jpg" alt="Дете 1">
            <img src="images/child2.jpg" alt="Дете 2">
        </section>

        <section id="blog">
            <h2>Блог</h2>
            <!-- Последни новини и обновления -->
            <article>
                <h3>Новинарище</h3>
                <p>...</p>
                <a href="#post1">Прочетете повече</a>
            </article>
        </section>

        <section id="contact">
            <h2>Контакти</h2>
            <!-- Форма за контакт и информация за адрес, телефон и електронна поща -->
            <form action="#" method="post">
                <label for="name">Име:</label>
                <input type="text" id="name" name="name" required>

                <label for="email">Електронен имейл:</label>
                <input type="email" id="email" name="email" required>

                <label for="message">Съобщение:</label>
                <textarea id="message" name="message" rows="4" required></textarea>

                <button type="submit" class="button primary">Изпращане</button>
            </form>
        </section>
    </main>

    <footer>
        <!-- Контакти и права за авторство -->
        <p>&copy; 2023 KinderGarden. Всички права запазени.</p>
    </footer>
</body>
</html>
```

## Описание на услугите (services.html)
```html
<!DOCTYPE html>
<html lang="bg">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Услуги - KinderGarden</title>
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <header>
        <nav>
            <!-- Меню с линкове към домашна страница, описание на услугите, галерия и блог -->
        </nav>
    </header>

    <main>
        <section id="services">
            <h1>Наши услуги</h1>
            <!-- Кратко описание на различните услуги -->
            <div class="service">
                <h2>Редовни класове</h2>
                <p>...</p>
            </div>
            <div class="service">
                <h2>Индивидуално обучение</h2>
                <p>...</p>
            </div>
        </section>
    </main>

    <footer>
        <!-- Контакти и права за авторство -->
        <p>&copy; 2023 KinderGarden. Всички права запазени.</p>
    </footer>
</body>
</html>
```

## Галерия (gallery.html)
```html
<!DOCTYPE html>
<html lang="bg">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Галерия - KinderGarden</title>
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <header>
        <nav>
            <!-- Меню с линкове към домашна страница, описание на услугите, галерия и блог -->
        </nav>
    </header>

    <main>
        <section id="gallery">
            <h1>Галерия</h1>
            <!-- Снимки на ученици и сграда -->
            <img src="images/child1.jpg" alt="Дете 1">
            <img src="images/child2.jpg" alt="Дете 2">
        </section>
    </main>

    <footer>
        <!-- Контакти и права за авторство -->
        <p>&copy; 2023 KinderGarden. Всички права запазени.</p>
    </footer>
</body>
</html>
```

## Блог (blog.html)
```html
<!DOCTYPE html>
<html lang="bg">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Блог - KinderGarden</title>
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <header>
        <nav>
            <!-- Меню с линкове към домашна страница, описание на услугите, галерия и блог -->
        </nav>
    </header>

    <main>
        <section id="blog">
            <h1>Блог</h1>
            <!-- Последни новини и обновления -->
            <article>
                <h2>Новинарище</h2>
                <p>...</p>
                <a href="#post1">Прочетете повече</a>
            </article>
        </section>
    </main>

    <footer>
        <!-- Контакти и права за авторство -->
        <p>&copy; 2023 KinderGarden. Всички права запазени.</p>
    </footer>
</body>
</html>
```

## Контакти (contact.html)
```html
<!DOCTYPE html>
<html lang="bg">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Контакти - KinderGarden</title>
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <header>
        <nav>
            <!-- Меню с линкове към домашна страница, описание на услугите, галерия и блог -->
        </nav>
    </header>

    <main>
        <section id="contact">
            <h1>Контакти</h1>
            <!-- Форма за контакт и информация за адрес, телефон и електронна поща -->
            <form action="#" method="post">
                <label for="name">Име:</label>
                <input type="text" id="name" name="name" required>

                <label for="email">Електронен имейл:</label>
                <input type="email" id="email" name="email" required>

                <label for="message">Съобщение:</label>
                <textarea id="message" name="message" rows="4" required></textarea>

                <button type="submit" class="button primary">Изпращане</button>
            </form>
        </section>
    </main>

    <footer>
        <!-- Контакти и права за авторство -->
        <p>&copy; 2023 KinderGarden. Всички права запазени.</p>
    </footer>
</body>
</html>
```

## Записване на дете (signup.html)
```html
<!DOCTYPE html>
<html lang="bg">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Записване на дете - KinderGarden</title>
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <header>
        <nav>
            <!-- Меню с линкове към домашна страница, описание на услугите, галерия и блог -->
        </nav>
    </header>

    <main>
        <section id="signup">
            <h1>Записване на дете</h1>
            <!-- Форма за записване на детето -->
            <form action="#" method="post">
                <label for="name">Име:</label>
                <input type="text" id="name" name="name" required>

                <label for="age">Възраст:</label>
                <input type="number" id="age" name="age" min="1" required>

                <label for="email">Електронен имейл:</label>
                <input type="email" id="email" name="email" required>

                <label for="phone">Телефон:</label>
                <input type="tel" id="phone" name="phone" required>

                <label for="conditions">Прочетете и одобрите условията за записване:</label>
                <input type="checkbox" id="conditions" name="conditions" required>

                <button type="submit" class="button primary">Записвам се</button>
            </form>
        </section>
    </main>

    <footer>
        <!-- Контакти и права за авторство -->
        <p>&copy; 2023 KinderGarden. Всички права запазени.</p>
    </footer>
</body>
</html>
```
