"""Terms, refund policy and prices for the Bridge Con website (used by build.py).

Paddle (the reseller for purchases made outside the App Store) reviews these pages
before it approves a checkout domain: it wants the seller's name, the products and
prices, terms that name Paddle as Merchant of Record, and a refund policy.
"""

# The name purchases are made from: the Paddle account's legal business name.
SELLER = "SmartNavTools"
REFUND_DAYS = 14

# Same products and USD prices as the App Store; prices include tax.
PRODUCTS = [
    ("Bridge Con — All tools", "18.99"), ("Celestial", "4.99"), ("Tides", "4.99"),
    ("Checklists", "2.99"), ("Rest hours", "2.99"), ("Port info", "2.99"),
    ("Compass error book", "1.99"), ("Air draft", "1.99"), ("Journal", "1.99"),
    ("IAMSAR", "1.99"), ("True wind from sea state", "0.99"), ("IALA buoyage", "0.99"),
]

L = {
"en": dict(
    nav_terms="Terms", nav_refund="Refunds",
    terms_title="Terms of sale and use", refund_title="Refund policy",
    prices_title="Products and prices",
    prices_note="One-time purchases in US dollars, tax included. No subscription. GMDSS, the vessel identifier and ETA are free, every other tool has a free part, and everything can be tried free for 7 days.",
    terms=[
        ("Who sells", f"Bridge Con is made by {SELLER}. In the App Store, Apple sells it under Apple's terms. Outside the App Store (the Android app), our order process is conducted by our online reseller Paddle.com. Paddle.com is the Merchant of Record for all our orders. Paddle provides all customer service inquiries and handles returns."),
        ("What you buy", "Each purchase is a one-time payment for lifetime access to the tool you choose (or to all tools), on your own devices, including later updates. It is a licence for personal or professional use by you; it may not be resold."),
        ("How access works", "The Android app shows your purchases from a random identifier stored on the phone; no account is needed. The receipt email from Paddle has a link that moves the purchase to a new phone. Keep that email."),
        ("Navigation safety", "Bridge Con helps the watch. It does not replace the ship's SMS, official charts, tide tables and publications, or the Master's orders. Tides are the astronomical prediction; weather, pressure and river flow change the real level."),
        ("Liability", "The app is provided as is. To the extent the law allows, we are not liable for losses that come from relying on it at sea. Nothing here limits rights you have under consumer law."),
        ("Changes and contact", "We may update these terms; the version on this page, with its date, applies. Questions: "),
    ],
    refund=[
        ("Purchases outside the App Store", f"If Bridge Con isn't right for you, ask for a full refund within {REFUND_DAYS} days of purchase — no reason needed. Reply to the Paddle receipt email, use paddle.net, or write to us. The refunded tool locks again."),
        ("App Store purchases", "Apple handles refunds for purchases made in the App Store: reportaproblem.apple.com."),
        ("Contact", "Write to "),
    ],
    privacy_extra=[
        ("Android app", "On Android your data is kept on your phone only and is not synced. Notifications, microphone and speech recognition work as described above, using Android's own services."),
        ("Purchases outside the App Store", "Purchases in the Android app are made through Paddle.com, our reseller and Merchant of Record: Paddle collects your email and payment details to take the payment and send the receipt, under Paddle's privacy policy (paddle.com/legal/privacy). The purchase is recorded with RevenueCat, the service that tells the app what you own, against a random identifier from your phone — no name or contact details. We see the order in Paddle (your email and what you bought) only to handle refunds and support."),
    ],
),
"uk": dict(
    nav_terms="Умови", nav_refund="Повернення",
    terms_title="Умови продажу та використання", refund_title="Повернення коштів",
    prices_title="Продукти й ціни",
    prices_note="Разові покупки в доларах США, податок включено. Без підписки. ГМЗЛБ, визначення судна за вогнями та ETA — безкоштовно, у кожному іншому інструменті є безкоштовна частина, і все можна спробувати 7 днів безкоштовно.",
    terms=[
        ("Хто продає", f"Bridge Con створює {SELLER}. В App Store програму продає Apple за умовами Apple. Поза App Store (програма для Android) замовлення оформлює наш онлайн-реселер Paddle.com. Paddle.com є продавцем (Merchant of Record) для всіх наших замовлень. Paddle відповідає на запити покупців і обробляє повернення."),
        ("Що ви купуєте", "Кожна покупка — разова оплата довічного доступу до вибраного інструмента (або всіх інструментів) на ваших пристроях, з наступними оновленнями. Це ліцензія для вашого особистого чи професійного використання; перепродувати її не можна."),
        ("Як працює доступ", "Програма для Android визначає покупки за випадковим ідентифікатором на телефоні; акаунт не потрібен. У листі-квитанції від Paddle є посилання, що переносить покупку на новий телефон. Збережіть цей лист."),
        ("Безпека мореплавства", "Bridge Con допомагає вахті, але не замінює СУБ судна, офіційні карти, таблиці припливів і посібники чи розпорядження капітана. Припливи — астрономічний прогноз; погода, тиск і стік річок змінюють реальний рівень."),
        ("Відповідальність", "Програма надається «як є». У межах, дозволених законом, ми не відповідаємо за збитки від покладання на неї в морі. Ніщо тут не обмежує ваших прав споживача."),
        ("Зміни й контакти", "Ми можемо оновлювати ці умови; діє версія на цій сторінці з її датою. Питання: "),
    ],
    refund=[
        ("Покупки поза App Store", f"Якщо Bridge Con вам не підходить, попросіть повне повернення коштів протягом {REFUND_DAYS} днів після покупки — без пояснень. Дайте відповідь на лист-квитанцію Paddle, скористайтеся paddle.net або напишіть нам. Інструмент після повернення знову закривається."),
        ("Покупки в App Store", "Повернення за покупки в App Store обробляє Apple: reportaproblem.apple.com."),
        ("Контакти", "Пишіть на "),
    ],
    privacy_extra=[
        ("Програма для Android", "На Android дані зберігаються лише на телефоні й не синхронізуються. Сповіщення, мікрофон і розпізнавання мовлення працюють, як описано вище, через служби Android."),
        ("Покупки поза App Store", "Покупки в програмі для Android здійснюються через Paddle.com — нашого реселера й продавця (Merchant of Record): Paddle отримує вашу пошту й платіжні дані, щоб прийняти оплату й надіслати квитанцію, за політикою конфіденційності Paddle (paddle.com/legal/privacy). Покупка записується в RevenueCat — службі, яка повідомляє програмі, що у вас куплено, — за випадковим ідентифікатором з телефона, без імені чи контактів. Замовлення в Paddle (вашу пошту й покупку) ми бачимо лише для повернень і підтримки."),
    ],
),
"ru": dict(
    nav_terms="Условия", nav_refund="Возврат",
    terms_title="Условия продажи и использования", refund_title="Возврат средств",
    prices_title="Продукты и цены",
    prices_note="Разовые покупки в долларах США, налог включён. Без подписки. ГМССБ, определение судна по огням и ETA — бесплатно, в каждом другом инструменте есть бесплатная часть, и всё можно попробовать 7 дней бесплатно.",
    terms=[
        ("Кто продаёт", f"Bridge Con создаёт {SELLER}. В App Store приложение продаёт Apple на условиях Apple. Вне App Store (приложение для Android) заказ оформляет наш онлайн-реселлер Paddle.com. Paddle.com является продавцом (Merchant of Record) для всех наших заказов. Paddle отвечает на запросы покупателей и обрабатывает возвраты."),
        ("Что вы покупаете", "Каждая покупка — разовая оплата пожизненного доступа к выбранному инструменту (или ко всем инструментам) на ваших устройствах, с последующими обновлениями. Это лицензия для вашего личного или профессионального использования; перепродавать её нельзя."),
        ("Как работает доступ", "Приложение для Android определяет покупки по случайному идентификатору на телефоне; аккаунт не нужен. В письме-квитанции от Paddle есть ссылка, которая переносит покупку на новый телефон. Сохраните это письмо."),
        ("Безопасность мореплавания", "Bridge Con помогает вахте, но не заменяет СУБ судна, официальные карты, таблицы приливов и пособия или распоряжения капитана. Приливы — астрономический прогноз; погода, давление и сток рек меняют реальный уровень."),
        ("Ответственность", "Приложение предоставляется «как есть». В пределах, разрешённых законом, мы не отвечаем за убытки от того, что на него полагались в море. Ничто здесь не ограничивает ваших прав потребителя."),
        ("Изменения и контакты", "Мы можем обновлять эти условия; действует версия на этой странице с её датой. Вопросы: "),
    ],
    refund=[
        ("Покупки вне App Store", f"Если Bridge Con вам не подходит, запросите полный возврат средств в течение {REFUND_DAYS} дней после покупки — без объяснений. Ответьте на письмо-квитанцию Paddle, воспользуйтесь paddle.net или напишите нам. Инструмент после возврата снова закрывается."),
        ("Покупки в App Store", "Возвраты за покупки в App Store обрабатывает Apple: reportaproblem.apple.com."),
        ("Контакты", "Пишите на "),
    ],
    privacy_extra=[
        ("Приложение для Android", "На Android данные хранятся только на телефоне и не синхронизируются. Уведомления, микрофон и распознавание речи работают, как описано выше, через службы Android."),
        ("Покупки вне App Store", "Покупки в приложении для Android проходят через Paddle.com — нашего реселлера и продавца (Merchant of Record): Paddle получает вашу почту и платёжные данные, чтобы принять оплату и отправить квитанцию, по политике конфиденциальности Paddle (paddle.com/legal/privacy). Покупка записывается в RevenueCat — службе, которая сообщает приложению, что у вас куплено, — по случайному идентификатору с телефона, без имени и контактов. Заказ в Paddle (вашу почту и покупку) мы видим только для возвратов и поддержки."),
    ],
),
}
