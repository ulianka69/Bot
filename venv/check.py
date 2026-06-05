import vk_api

TOKEN = 'vk1.a.OqrXXH5LCYjLZTiu1-vD3wl0wJItvuUYCR7jUcONtSkzLypdld9YGlQXvXNuX195kLfbQFHnql5kg4G4uQ_HZpl5QHw30s1-hIO0apANDeyAAXjhdmbTy0Z19kCnPTwn6f1THRN49gpGew2VRlQwrxenhN-jLXna-sdUZg26pAQ4oVa3R5KKOCXHXCq-7YnAc2lNJZNPeXI8TvTh7OH_cw'
GROUP_ID = 239360973

vk = vk_api.VkApi(token=TOKEN)

try:
    # Пытаемся узнать, чей это токен
    user_info = vk.method('users.get')
    print(f"⚠️ СТОП! Это токен ПОЛЬЗОВАТЕЛЯ: {user_info[0]['first_name']} {user_info[0]['last_name']}")
    print("❌ Для работы бота через VkBotLongPoll нужен токен СООБЩЕСТВА.")
    print("👉 Вернитесь в настройки ВК и пролистайте страницу 'Работа с API' В САМЫЙ НИЗ.")

except vk_api.exceptions.ApiError:
    # Если users.get не сработал, возможно, это всё-таки токен сообщества
    try:
        group_info = vk.method('groups.getById', {'group_id': GROUP_ID})
        print(f"✅ Это токен СООБЩЕСТВА: '{group_info[0]['name']}'")

        # Проверяем Long Poll
        lp = vk.method('groups.getLongPollServer', {'group_id': GROUP_ID})
        print("🎉 ОТЛИЧНО! Long Poll работает. Можете запускать основной bot.py")
    except vk_api.exceptions.ApiError as e:
        print(f"❌ Ошибка доступа: {e}")
        print("1. Убедитесь, что в настройках группы включен 'Long Poll API'.")
        print("2. Убедитесь, что GROUP_ID указан верно (только цифры).")