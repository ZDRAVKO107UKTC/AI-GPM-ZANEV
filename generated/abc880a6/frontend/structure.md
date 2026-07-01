```markdown
# Уебсайт "What to do in a kindergarden"

## HTML / CSS структура и markup конвенции

### Обща структура на сайта

```html
<!DOCTYPE html>
<html lang="bg">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>What to do in a kindergarden</title>
  <link rel="stylesheet" href="https://stackpath.bootstrapcdn.com/bootstrap/4.5.2/css/bootstrap.min.css">
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <!-- Навигационен меню -->
  <nav class="navbar navbar-expand-lg navbar-light bg-light">
    <a class="navbar-brand" href="#">What to do in a kindergarden</a>
    <button class="navbar-toggler" type="button" data-toggle="collapse" data-target="#navbarNav" aria-controls="navbarNav" aria-expanded="false" aria-label="Toggle navigation">
      <span class="navbar-toggler-icon"></span>
    </button>
    <div class="collapse navbar-collapse" id="navbarNav">
      <ul class="navbar-nav ml-auto">
        <li class="nav-item active">
          <a class="nav-link" href="#">Дейности</a>
        </li>
        <li class="nav-item">
          <a class="nav-link" href="#">Правила</a>
        </li>
        <li class="nav-item">
          <a class="nav-link" href="#">Контакти</a>
        </li>
      </ul>
    </div>
  </nav>

  <!-- Съдържание на сайта -->
  <main role="main" class="container">
    <h1>Дейности и учебни акации за различни възрастни групи</h1>
    <div class="row">
      <div class="col-md-4">
        <h2>Младши деца (3-5 години)</h2>
        <p>Описание на дейностите за младши деца.</p>
      </div>
      <div class="col-md-4">
        <h2>Средни групи (6-8 години)</h2>
        <p>Описание на дейностите за средни групи.</p>
      </div>
      <div class="col-md-4">
        <h2>Старши деца (9-11 години)</h2>
        <p>Описание на дейностите за старши деца.</p>
      </div>
    </div>

    <!-- Форма за заявки -->
    <section id="contact">
      <h2>Свържете се с нас</h2>
      <form>
        <div class="form-group">
          <label for="name">Име:</label>
          <input type="text" class="form-control" id="name" placeholder="Вашето име">
        </div>
        <div class="form-group">
          <label for="email">Електронна поща:</label>
          <input type="email" class="form-control" id="email" placeholder="Вашата електронна поща">
        </div>
        <div class="form-group">
          <label for="message">Съобщение:</label>
          <textarea class="form-control" id="message" rows="3"></textarea>
        </div>
        <button type="submit" class="btn btn-primary">Изпрати</button>
      </form>
    </section>
  </main>

  <!-- Подвал на сайта -->
  <footer class="footer mt-auto py-3 bg-light">
    <div class="container">
      <span class="text-muted">© 2021 What to do in a kindergarden. Всички права запазени.</span>
    </div>
  </footer>

  <script src="https://code.jquery.com/jquery-3.5.1.slim.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/@popperjs/core@2.9.3/dist/umd/popper.min.js"></script>
  <script src="https://stackpath.bootstrapcdn.com/bootstrap/4.5.2/js/bootstrap.min.js"></script>
</body>
</html>
```

### Спецификации за HTML елементи

- **`<nav>`**: Навигационен меню, което се адаптира за малки устройства.
- **`<main>`**: Основното съдържание на сайта.
- **`<section>`**: Раздел на страницата, като "Свържете се с нас".
- **`<form>`**: Форма за заявки, включващи полета за име, електронна поща и съобщение.

### Спецификации за CSS стили

- **Bootstrap**: Използване на Bootstrap за адаптивен дизайн.
- **Собствени стили**: Файл `styles.css`, който може да съдържа допълнителни стили за конкретната тема и дизайна.

### Спецификации за JavaScript

- **Bootstrap JS**: Използване на Bootstrap JS за функционалности като адаптивно меню и модални прозорца.

Тази структура и конвенции позволяват разработката на ефективен, адаптивен и потребителски приятен уебсайт за "What to do in a kindergarden".
