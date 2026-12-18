# Діаграма Ганта

```mermaid
gantt
    title Облік поселення в гуртожиток (CPM 42.83 дн., дедлайн 60 дн.)
    dateFormat YYYY-MM-DD
    excludes weekends

    section 1. Аналіз і дизайн
    1.1 Вимоги, БД та UI (Dev1)             :crit, p11, 2026-09-07, 4d
    1.2 Середовище та CI (Dev2)             :crit, p12, after p11, 3d

    section 2. Подання заявки
    2.1 Форма й завантаження (Dev1)         :p21, after p12, 6d
    2.2 Валідація і статус (Dev2)           :p22, after p21, 4d

    section 3. Черга й пільги
    3.1 Рушій правил пільг (Dev1)           :crit, p31, after p12, 6d
    3.2 Пріоритетна черга (Dev2)            :crit, p32, after p31, 5d

    section 4. Розподіл кімнат
    4.1 Алгоритм розподілу (Dev1)           :crit, p41, after p32, 6d
    4.2 Ордери та історія (Dev2)            :p42, after p41, 4d

    section 5. Оплата й нагадування
    5.1 Нарахування й квитанції (Dev2)      :crit, p51, after p41, 5d
    5.2 Нагадування прострочень (Dev1)      :crit, p52, after p51, 3d

    section 6. Кабінет адміністрації
    6.1 Керування чергою (Dev1)             :p61, after p32, 5d
    6.2 Звітність і накази (Dev2)           :p62, after p61, 3d

    section 7. Якість і запуск
    7.1 Автотести й багфікс (QA)            :crit, p71, after p52, 6d
    7.2 Деплой та приймання (PM)            :crit, p72, after p71, 3d
```
