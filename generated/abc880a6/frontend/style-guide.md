# CSS Архитектура

## Основни принципи на CSS архитектурата

Архитектурата на проекта е основана на принципите на чистота, съдържимост и поддръжливост. Можем да разделим стиловете в следните категории:

1. **Базови стили**: Стилите за общо изглеждане на елементите.
2. **Специфични стили**: Стилите за конкретни компоненти и секции.
3. **Медиа-запитки**: Стилите за адаптивен дизайн.

## Базови стили

Базовите стили се използват за задаване на основни параметри като цветове, шрифтове и отстояния. Те са дефинирани в файл `styles/base.css`.

```css
/* base.css */

body {
  font-family: 'Open Sans', sans-serif;
  background-color: #ffffff;
  color: #333333;
  margin: 0;
  padding: 0;
}

h1, h2, h3, h4, h5, h6 {
  font-weight: normal;
  color: #0056b3;
}

a {
  color: #0056b3;
  text-decoration: none;
}

a:hover {
  text-decoration: underline;
}
```

## Специфични стили

Специфичните стили са дефинирани за конкретни компоненти и секции на сайта. Те са разположени в файловете `styles/components.css` и `styles/pages.css`.

### Компоненти

```css
/* styles/components.css */

.btn {
  padding: 8px 16px;
  font-size: 14px;
  border-radius: 4px;
}

.btn-primary { background-color: #3498db; color: white; }

.form-control {
  padding: 10px;
  font-size: 16px;
  border-radius: 4px;
}

.img-fluid {
  max-width: 100%;
  height: auto;
}
```

### Страници

```css
/* styles/pages.css */

.home-page {
  background-color: #e0f7fa;
}

.menu-item {
  padding: 16px;
  border-bottom: 1px solid #c4e9ff;
}

.activity-section {
  margin-top: 24px;
}
```

## Медиа-запитки

Медиа-запитките се използват за адаптивен дизайн и позволяват стиловете да променят според размера на екрана. Те са дефинирани в файл `styles/media.css`.

```css
/* styles/media.css */

@media (max-width: 768px) {
  .menu-item {
    padding: 12px;
  }
}

@media (min-width: 992px) {
  .container {
    max-width: 960px;
  }
}
```

# Променливи

Променливите са полезни за поддържанието и актуализирането на стиловете. Те могат да бъдат дефинирани в файла `styles/variables.css`.

```css
/* styles/variables.css */

:root {
  --primary-color: #0056b3;
  --secondary-color: #e74c3c;
  --background-color: #ffffff;
  --text-color: #333333;
  --font-family: 'Open Sans', sans-serif;
}

.btn-primary {
  background-color: var(--primary-color);
  color: white;
}

.form-control:focus {
  box-shadow: 0 0 5px var(--primary-color);
}
```

# Layout подход

Методът за стилизиране на layout е базиран на принципите на чистота и поддръжливост. Следващата структура е използвана за layout:

1. **Container**: Основен контейнер за всички секции.
2. **Header**: Панел с лого и основно меню.
3. **Main Content**: Основният контент на страницата.
4. **Footer**: Подвал с информация за авторство и контакти.

```html
<!-- index.html -->

<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Сайт на детския сад</title>
  <link rel="stylesheet" href="styles/base.css">
  <link rel="stylesheet" href="styles/components.css">
  <link rel="stylesheet" href="styles/pages.css">
  <link rel="stylesheet" href="styles/variables.css">
  <link rel="stylesheet" href="styles/media.css">
</head>
<body>
  <div class="container">
    <header>
      <h1>Детски сад</h1>
      <nav>
        <ul>
          <li><a href="#home">Домашна страница</a></li>
          <li><a href="#activities">Дейности</a></li>
          <li><a href="#rules">Правила</a></li>
          <li><a href="#contact">Контакти</a></li>
        </ul>
      </nav>
    </header>

    <main id="home">
      <h2>Домашна страница</h2>
      <p>Обща информация за детския сад.</p>
    </main>

    <footer>
      <p>&copy; 2023 Детски сад. Всички права запазени.</p>
    </footer>
  </div>
</body>
</html>
```

## Стилова структура

Стиловете са организирани в отделни файлове за по-голяма чистота и поддръжливост. Тези файлове са импортирани в основния CSS файл.

```css
/* styles/main.css */

@import url('base.css');
@import url('components.css');
@import url('pages.css');
@import url('variables.css');
@import url('media.css');
```

Тази структура позволява лесно поддръжане и актуализиране на стиловете, асигурява чистота и консистентност в проекта.
