
import os
from dotenv import load_dotenv
from langchain_gigachat import GigaChat
from langchain_core.messages import SystemMessage, AIMessage, HumanMessage
from gigachat.exceptions import (
    AuthenticationError,
    RateLimitError,
    ServerError,
    GigaChatException,
)
load_dotenv()
API_KEY = os.getenv("SBER_KEY")
print(API_KEY)

SystemPrompt = """Твоя задача — генерировать истории появления разных фруктов. В ответе 1 фрукт. Ответ не больше 550 символов

ПРИМЕРЫ ПРАВИЛЬНЫХ ОТВЕТОВ:
- "Гранат: Гранат родом из Персии и символизирует бессмертие в древних мифах. Мощный антиоксидант — защищает клетки от старения.

Польза для сердца — снижает давление и «плохой» холестерин.

Укрепляет иммунитет — много витамина С.

Борется с воспалением — полезен при болях в суставах.

Противомикробное действие — помогает при инфекциях.

Поддержка памяти — улучшает работу мозга.

Важно: гранатовый сок содержит много сахара, а зерна лучше есть с клетчаткой."

- "Папайя: Папайя происходит из Центральной Америки, где её называли 'плодом ангелов'. Мощный источник витамина C — один средний плод обеспечивает более 200% суточной нормы 

Улучшает пищеварение — содержит фермент папаин, расщепляющий белки, и много клетчатки 

Полезна для сердца — снижает давление и уровень «плохого» холестерина 

Богата антиоксидантами — каротиноиды, ликопин, бета-каротин защищают клетки от старения 

Помогает при воспалениях — уменьшает боль в суставах и хроническое воспаление 

Поддержка зрения — зеаксантин защищает глаза от вредного излучения и снижает риск макулярной дегенерации 

Укрепляет кости — витамин K улучшает усвоение кальция 

Иммуномодулирующее действие — экстракт листьев папайи может повышать уровень тромбоцитов при лихорадке Денге 

Важно: папайя низкокалорийна (около 42 ккал на 100 г), не содержит крахмала, полезна при контроле веса ."
"""

history = [
    SystemMessage(content=SystemPrompt),
    HumanMessage(content="Каждый новый ответ пусть будет про новый фрукт"),
    HumanMessage(content="Следующий фрукт"),# <-- ЭТО КЛЮЧЕВОЙ МОМЕНТ!,
    # AIMessage(content="Киви: История киви началась в Новой Зеландии, где дикорастущие ягоды были обнаружены местными маори. Маори дали ягоде имя «kiwifruit», от названия птицы киви, символизировавшей землю и плодородие."),
    # AIMessage(content="Манго: Манго родом из Индии, причём местные жители считают манго священным плодом, подаренным людям богами.")
]

def sync_example():
    global history
    """Пример синхронного использования GigaChat"""
    try:

        llm = GigaChat(
            credentials=API_KEY,
            verify_ssl_certs=False,
            scope="GIGACHAT_API_PERS",
           # model="GigaChat-2-Pro",
           # model="GigaChat-2-Max",
            temperature=0.9
        )

        history.append((HumanMessage(content="следующий")))
        response = llm.invoke(history)

        print(response.content)
        new_response = response.content
        used_fruits = []
        for msg in history:
            if hasattr(msg, 'content') and ':' in msg.content:
                fruit_name = msg.content.split(':')[0].strip()
                used_fruits.append(fruit_name)

        # Если фрукт повторился - послать дополнительный запрос
        response_fruit = new_response.split(':')[0].strip()
        if response_fruit in used_fruits:
            print(f"Предупреждение: фрукт '{response_fruit}' уже был!")
            # Можно отправить повторный запрос с просьбой выбрать другой


        history.append(AIMessage(content=response.content))

    except AuthenticationError:
        print("Ошибка аутентификации. Проверьте API_KEY.")
    except RateLimitError as e:
        print(f"Достигнут лимит запросов. Повторите через {e.retry_after} секунд.")
    except ServerError as e:
        print(f"Ошибка сервера: {e}")
    except GigaChatException as e:
        print(f"Ошибка GigaChat: {e}")
    return response.content

if __name__ == "__main__":
    print("--- Синхронный пример ---")

    while True:
        sync_example()


