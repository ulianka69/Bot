import vk_api

TOKEN = 'vk1.a.GOxWce75FTk1K1IZ-0v09viNDeENlwnClMQNyDQzahx3ewQ34ozQm0_LQZR6gOTqIPVdqlrNi5HpABWZGHEQMRgqshuS44k63pDKx-dciyHX_MmT5G718YLaXWcIyCZqJ2f3iqBxEXqHNXfhBAOy0D7dZdpsjQZj7vrGtV4LjMrCsPJNvkebMwpspeDDZd84_h_s2KdyEPL8p30GiFOFvw'
GROUP_ID = 239360973
ADMIN_ID = 640535226

vk = vk_api.VkApi(token=TOKEN)

print("🔍 Проверяем токен и настройки...")

try:
    # 1. Проверяем, видит ли токен нашу группу
    group_info = vk.method('groups.getById', {'group_id': GROUP_ID})
    print(f"✅ Токен принят! Группа найдена: '{group_info[0]['name']}'")

    # 2. Проверяем, работает ли Long Poll
    print("🔍 Проверяем сервер Long Poll...")
    lp_info = vk.method('groups.getLongPollServer', {'group_id': GROUP_ID})
    print("🎉 ПОБЕДА! Long Poll сервер успешно получен.")
    print("🚀 Ваш основной файл bot.py теперь ДОЛЖЕН работать!")

except vk_api.exceptions.ApiError as e:
    error_str = str(e)
    print(f"❌ ОШИБКА ВК: {error_str}")

    if "[5]" in error_str:
        print("\n➡️ ПРИЧИНА: Токен неверный или это токен ПОЛЬЗОВАТЕЛЯ.")
        print(
            "➡️ РЕШЕНИЕ: Управление -> Работа с API -> ПРОЛИСТАЙТЕ В САМЫЙ НИЗ до раздела 'Ключи доступа сообщества' -> Создайте ключ.")
    elif "[15]" in error_str:
        print("\n➡️ ПРИЧИНА: Long Poll API выключен или нет прав.")
        print(
            "➡️ РЕШЕНИЕ 1: Управление -> Работа с API -> Long Poll API -> Включите переключатель и выберите версию 5.131.")
        print("➡️ РЕШЕНИЕ 2: Управление -> Сообщения -> Включите 'Сообщения сообщества' и нажмите 'Сохранить'.")
    else:
        print("\n➡️ ПРИЧИНА: Возможно, неверно указан GROUP_ID.")
        print("➡️ РЕШЕНИЕ: В GROUP_ID должны быть ТОЛЬКО цифры (без слова club и без минуса).")