import streamlit as st
from linguist import get_linguist_response

st.set_page_config(page_title="Sözlik AI — Филологический ассистент", page_icon="🎓")

st.title("🎓 Sözlik AI — Филологический ассистент")
st.markdown("Помощник по каракалпакскому языку и лингвистике.")

# Input section
text_input = st.text_area("Введите фразу или слово для обработки (RU/UZ/EN):", placeholder="Например: Салем, калайсан?")

# Mode selector
mode = st.radio(
    "Выберите режим:",
    ["Перевод и разбор", "Ситуативный диалог", "Этимология"],
    horizontal=True
)

# Complexity level
level = st.select_slider(
    "Уровень сложности:",
    options=["Начальный", "Средний", "Продвинутый"]
)

if st.button("Обработать"):
    if text_input.strip():
        with st.spinner("Анализирую..."):
            try:
                result = get_linguist_response(text_input, mode, level)
                
                if mode == "Перевод и разбор":
                    st.success("Результат разбора:")
                    st.info(result)
                elif mode == "Ситуативный диалог":
                    st.success("Сценарий диалога:")
                    st.success(result)
                else:
                    st.success("Этимологическая справка:")
                    st.info(result)
                    
            except Exception as e:
                st.error(f"Произошла ошибка: {e}")
    else:
        st.warning("Пожалуйста, введите текст.")
