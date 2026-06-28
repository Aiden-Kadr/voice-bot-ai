# services/llm_engine.py

def get_rag_context(user_query):
    """
    Имитация поиска в базе знаний (RAG).
    В реальном проекте здесь будет поиск по векторной БД (ChromaDB/Pinecone).
    """
    knowledge_base = {
        "график": "Мы работаем 5/2, с 09:00 до 18:00.",
        "контакты": "Наш офис находится в Петропавловске, ул. Примерная, 1.",
        "ai": "Я — AI-диспетчер, разработанный на базе LLM для оптимизации работы центра."
    }
    
    # Очень примитивный поиск по ключевым словам
    for key in knowledge_base:
        if key in user_query.lower():
            return knowledge_base[key]
    return "Информации по этому вопросу нет в базе данных."

def generate_ai_response(user_query):
    """
    Функция, которая объединяет контекст и запрос.
    """
    context = get_rag_context(user_query)
    
    # В будущем здесь будет вызов API OpenAI или другой LLM
    prompt = f"Контекст: {context}. Вопрос пользователя: {user_query}. Ответь вежливо."
    
    # Имитация ответа от LLM
    return f"AI Ответ: [на базе: {context}] -> {user_query}"