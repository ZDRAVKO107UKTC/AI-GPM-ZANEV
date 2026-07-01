```markdown
# Стил за KinderGarden Website

## CSS Архитектура

### 1. Структура на проекта
Проектът е организиран по следната структура:
- `css/`: Каталог за CSS файлове.
- `css/base/`: Основни стилове и сброси.
- `css/components/`: Стилovi за конкретни компоненти (кнопки, форми, карти).
- `css/layouts/`: Стилове за различни layout-ове (домашна страница, галерия, блог).
- `css/pages/`: Стилове за конкретни страници.
- `css/responsive/`: Стилове за адаптивност.

### 2. Променливи
За поддържливост и удобство в менирането на дизайн, са използвани променливи (CSS Custom Properties):
```css
:root {
  --primary-color: #FFA500;
  --secondary-color: #F8F9FA;
  --text-color: #333333;
  --background-color: #FFFFFF;
  
  --button-height: 50px;
  --input-width: 300px;
  --gallery-card-size: 150px;
}
```

### 3. Layout Подход
Се използва flexbox и grid за по-гълбоки layout решения:
```css
/* Домашна страница */
.home {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: space-around;
}

/* Галерия */
.gallery {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(var(--gallery-card-size), 1fr));
  gap: var(--medium);
}
```

### 4. Стил за бутони
```css
.button {
  padding: 0 var(--small);
  height: var(--button-height);
  background-color: var(--primary-color);
  color: var(--text-color);
  border: none;
  border-radius: 5px;
  cursor: pointer;
}

.button:hover {
  background-color: darken(var(--primary-color), 10%);
}
```

### 5. Стил за форми
```css
.input, .textarea {
  width: var(--input-width);
  padding: var(--small) var(--medium);
  border: 1px solid var(--secondary-color);
  border-radius: 5px;
}

.input:focus, .textarea:focus {
  outline: none;
  border-color: var(--primary-color);
}
```

### 6. Стил за карти
```css
.card {
  width: var(--gallery-card-size);
  padding: var(--small);
  border: 1px solid var(--secondary-color);
  border-radius: 5px;
}

.card img {
  width: 100%;
  height: auto;
}
```

### 7. Отстояния и тон
За поддържливост са използвани микси (mixins) за отстояния:
```css
@mixin spacing($size) {
  margin: $size;
  padding: $size;
}

.small-spacing {
  @include spacing(var(--small));
}

.medium-spacing {
  @include spacing(var(--medium));
}
```

Тези стилове и подходът предоставят еднообразен дизайн с поддържливост и удобство в менирането.
```
