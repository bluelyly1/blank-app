import streamlit as st

# 🎨  1. Делаем крутой тёмный фон для сайта
st.markdown(
    """
    <style>
    .stApp {
        background-color: #1a1a1a;
        color: #ffffff;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# 🚀  2. Главный заголовок сайта
st.title("Сайт программиста и геймера! 🎮 ")
st.write("Добро пожаловать на мою прокачанную страницу!")

# ✨  3. Вставляем ОФИЦИАЛЬНЫЙ загрузочный экран CS2 (Жёлтый фон + логотип)
st.write("### 🦅  Загрузка Counter-Strike 2...")
st.image("https://media.tenor.com/view/cs2-source2-cs-go-cs-gif-16604435147919611390", caption="Вход в игру...")

# 🔫  4. Реклама CS 2 и сайт Вантейк
st.write("---")
st.write("### 🔥  Моё любимое увлечение — Counter-Strike 2")
st.write("Играю в CS2 на Steam, набиваю часы и тренирую скилл! ⭐ ")

# Рекламный блок сайта Вантейк
st.info("🔥  Ищешь крутые сервера для тренировок и кастомизации в CS2? Заходи на ONETAKE!")

# Кнопка, которая ведёт на официальный сайт
st.link_button("🌐  Открыть сайт ONETAKE", "https://onetake.gg")

# Кнопка, которая ведёт прямо в их Дискорд-сервер
st.link_button("👾  Зайти в Discord ONETAKE", "https://discord.gg")

# 📱  5. Мои контакты (Юзеры в мессенджерах)
st.write("---")
st.write("### 💬  Как со мной связаться (Мои юзеры):")
st.success("📩  **Telegram:** @Majorkabrux (Blue_lyli)")
st.info("👾  **Discord:** ddr16gbee")

# 🎉  6. Интерактивная кнопка со спецэффектом
st.write("---")
if st.button("Запустить салют из шаров! 🎈 "):
    st.balloons()
