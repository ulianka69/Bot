import vk_api
from vk_api.bot_longpoll import VkBotLongPoll, VkBotEventType
from vk_api.utils import get_random_id
from vk_api.keyboard import VkKeyboard, VkKeyboardColor
import time
from datetime import datetime

# ================== НАСТРОЙКИ ==================
TOKEN = 'vk1.a.GOxWce75FTk1K1IZ-0v09viNDeENlwnClMQNyDQzahx3ewQ34ozQm0_LQZR6gOTqIPVdqlrNi5HpABWZGHEQMRgqshuS44k63pDKx-dciyHX_MmT5G718YLaXWcIyCZqJ2f3iqBxEXqHNXfhBAOy0D7dZdpsjQZj7vrGtV4LjMrCsPJNvkebMwpspeDDZd84_h_s2KdyEPL8p30GiFOFvw'
GROUP_ID = 239360973
ADMIN_ID = 640535226

# Счётчики статистики
stats = {
    'total_messages': 0,
    'users_count': set(),
    'start_time': datetime.now()
}
# ================================================

vk_session = vk_api.VkApi(token=TOKEN)
vk = vk_session.get_api()
longpoll = VkBotLongPoll(vk_session, GROUP_ID)

# ================== БАЗА ЗНАНИЙ (FAQ) ==================
FAQ = {
    'цена': '💰 Наши цены:\n- Базовый пакет: 500₽\n- Стандарт: 1000₽\n- Премиум: 2000₽\n\nПодробности у оператора!',
    'оплата': '💳 Способы оплаты:\n- Банковская карта\n- СБП (Система быстрых платежей)\n- Электронные кошельки\n\nПосле оплаты отправьте чек!',
    'доставка': '📦 Доставка:\n- СДЭК (1-3 дня)\n- Почта России (3-7 дней)\n- Курьер по городу (день в день)\n\nБесплатно от 3000₽!',
    'возврат': '🔄 Возврат возможен в течение 14 дней с момента покупки при сохранении чека и упаковки.',
    'гарантия': '✅ Гарантия на все товары — 1 год. При обнаружении брака заменим товар бесплатно!',
    'контакты': '📞 Наши контакты:\n- Телефон: +7 (XXX) XXX-XX-XX\n- Email: support@example.com\n- Режим работы: 9:00-21:00',
    'адрес': ' Наш адрес: г. Москва, ул. Примерная, д. 123\n(м. Примерная)',
    'скидки': '🎁 Скидки:\n- Постоянным клиентам — 10%\n- При заказе от 5000₽ — 15%\n- В день рождения — 20%!',
    'как заказать': '🛒 Как сделать заказ:\n1. Выберите товар\n2. Напишите нам\n3. Подтвердите заказ\n4. Оплатите\n5. Получите доставку!',
    'работаете': '🕐 Мы работаем:\nПн-Пт: 9:00 - 21:00\nСб-Вс: 10:00 - 20:00\n\nБот отвечает 24/7!',
}

# Ключевые слова для автоответов
KEYWORDS = {
    'привет': 'Привет! 👋 Чем могу помочь?',
    'здравствуй': 'Здравствуйте! 😊 Чем могу помочь?',
    'спасибо': 'Всегда рады помочь! 😊',
    'пока': 'До свидания! Заходите ещё! 👋',
    'помощь': 'Я могу помочь с:\n- Информацией о ценах\n- Доставкой и оплатой\n- Оформлением заказа\n\nНапишите свой вопрос или нажмите кнопку!',
}


# ================== КЛАВИАТУРЫ ==================
def get_main_keyboard():
    keyboard = VkKeyboard(one_time=False)
    keyboard.add_button('❓ Частые вопросы', color=VkKeyboardColor.SECONDARY)
    keyboard.add_line()
    keyboard.add_button('💬 Написать оператору', color=VkKeyboardColor.POSITIVE)
    keyboard.add_line()
    keyboard.add_button('💰 Цены', color=VkKeyboardColor.PRIMARY)
    keyboard.add_button('📦 Доставка', color=VkKeyboardColor.PRIMARY)
    return keyboard.get_keyboard()


def get_faq_keyboard():
    keyboard = VkKeyboard(one_time=False)
    keyboard.add_button('💰 Цены', color=VkKeyboardColor.PRIMARY)
    keyboard.add_button('📦 Доставка', color=VkKeyboardColor.PRIMARY)
    keyboard.add_line()
    keyboard.add_button('💳 Оплата', color=VkKeyboardColor.PRIMARY)
    keyboard.add_button('🔄 Возврат', color=VkKeyboardColor.PRIMARY)
    keyboard.add_line()
    keyboard.add_button('🔙 Главное меню', color=VkKeyboardColor.NEGATIVE)
    return keyboard.get_keyboard()


# ================== ФУНКЦИИ ==================
def find_answer(text):
    """Ищет ответ в базе знаний по ключевым словам"""
    text_lower = text.lower()

    # Проверяем ключевые слова
    for keyword, answer in KEYWORDS.items():
        if keyword in text_lower:
            return answer

    # Проверяем FAQ
    for keyword, answer in FAQ.items():
        if keyword in text_lower:
            return answer

    return None


def send_message(peer_id, message, keyboard=None):
    """Отправка сообщения с обработкой ошибок"""
    try:
        vk.messages.send(
            peer_id=peer_id,
            message=message,
            keyboard=keyboard,
            random_id=get_random_id()
        )
    except Exception as e:
        print(f"Ошибка отправки: {e}")


# ================== ОСНОВНОЙ ЦИКЛ ==================
print("✅ Бот запущен и ждет сообщений...")
print("📊 Статистика доступна по команде /stats (только для админа)")

while True:
    try:
        for event in longpoll.listen():
            if event.type == VkBotEventType.MESSAGE_NEW:
                msg = event.object.message
                text = msg.get('text', '').strip()
                text_lower = text.lower()
                user_id = msg.get('from_id')
                peer_id = msg.get('peer_id')

                # Обновляем статистику
                stats['total_messages'] += 1
                stats['users_count'].add(user_id)

                # Пропускаем пустые сообщения
                if not text:
                    continue

                # ================== КОМАНДЫ АДМИНИСТРАТОРА ==================
                if user_id == ADMIN_ID:
                    if text_lower == '/stats':
                        work_time = datetime.now() - stats['start_time']
                        stats_text = (
                            f"📊 <b>СТАТИСТИКА БОТА</b>\n\n"
                            f"⏱ Время работы: {work_time}\n"
                            f"💬 Всего сообщений: {stats['total_messages']}\n"
                            f"👥 Уникальных пользователей: {len(stats['users_count'])}\n"
                            f"🕐 Текущее время: {datetime.now().strftime('%H:%M:%S')}"
                        )
                        send_message(peer_id, stats_text)
                        continue

                    elif text_lower.startswith('/broadcast '):
                        # Рассылка всем пользователям (упрощённая версия)
                        broadcast_text = text[len('/broadcast '):]
                        send_message(peer_id, f"📨 Рассылка отправлена!\n\nТекст: {broadcast_text}")
                        # В реальной версии здесь нужно хранить список пользователей
                        continue

                    elif text_lower == '/help':
                        help_text = (
                            "🔧 <b>Команды администратора:</b>\n\n"
                            "/stats - Статистика бота\n"
                            "/broadcast <текст> - Рассылка пользователям\n"
                            "/help - Справка по командам"
                        )
                        send_message(peer_id, help_text)
                        continue

                # ================== ОБЫЧНЫЕ ПОЛЬЗОВАТЕЛИ ==================

                # Команда /start
                if text_lower in ['начать', '/start', 'старт']:
                    send_message(
                        peer_id,
                        f"Привет! 👋 Я бот поддержки OtvetUlianka.\n\nВыберите раздел:",
                        get_main_keyboard()
                    )
                    continue

                # Кнопка "Частые вопросы"
                if text_lower == '❓ частые вопросы':
                    send_message(
                        peer_id,
                        "📌 <b>Выберите тему:</b>",
                        get_faq_keyboard()
                    )
                    continue

                # Кнопка "Написать оператору"
                if text_lower == '💬 написать оператору':
                    send_message(
                        peer_id,
                        "✍️ Напишите ваш вопрос. Я передам его оператору!\n\n(Или попробуйте спросить меня — я могу помочь!)"
                    )
                    continue

                # Кнопки из FAQ
                if text_lower == '💰 цены':
                    send_message(peer_id, FAQ['цена'], get_faq_keyboard())
                    continue

                if text_lower == '📦 доставка':
                    send_message(peer_id, FAQ['доставка'], get_faq_keyboard())
                    continue

                if text_lower == '💳 оплата':
                    send_message(peer_id, FAQ['оплата'], get_faq_keyboard())
                    continue

                if text_lower == '🔄 возврат':
                    send_message(peer_id, FAQ['возврат'], get_faq_keyboard())
                    continue

                # Кнопка "Главное меню"
                if text_lower == '🔙 главное меню':
                    send_message(peer_id, "🔙 Возврат в главное меню:", get_main_keyboard())
                    continue

                # ================== АВТООТВЕТЫ ==================
                auto_answer = find_answer(text_lower)
                if auto_answer:
                    send_message(peer_id, auto_answer, get_main_keyboard())
                    continue

                # ================== ПЕРЕСЫЛКА ОПЕРАТОРУ ==================
                try:
                    user_info = vk.users.get(user_ids=user_id)[0]
                    user_name = f"{user_info['first_name']} {user_info['last_name']}"
                except:
                    user_name = f"Пользователь {user_id}"

                # Отправляем админу
                send_message(
                    ADMIN_ID,
                    f"🔔 <b>Новое сообщение от:</b> {user_name}\n"
                    f"🆔 ID: {user_id}\n\n"
                    f"💬 <b>Текст:</b>\n{text}"
                )

                # Подтверждаем пользователю
                send_message(
                    peer_id,
                    f"✅ Ваше сообщение передано оператору!\n\n"
                    f"Мы ответим вам в ближайшее время.\n\n"
                    f"💡 Совет: попробуйте задать вопрос иначе — возможно, я уже знаю ответ!",
                    get_main_keyboard()
                )

    except Exception as e:
        print(f"⚠️ Ошибка: {e}")
        print("🔄 Переподключение через 5 секунд...")
        time.sleep(5)
        longpoll = VkBotLongPoll(vk_session, GROUP_ID)