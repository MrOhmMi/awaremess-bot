import logging
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters
from langdetect import detect

# 🔑 Inserisci qui il token del tuo bot
TOKEN = 8286278001:AAGd10246hOjtjQFKpW-xNMI5P8E19Hrz3I

# Attiva log
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

# FAQ bilingue
faq_answers = {
    "guidelines": "📖 AWAREMESS GUIDELINES:\n\nModeration is a responsibility we share.\nAsk and respect pronouns. Avoid assumptions. No racism, sexism, homolesbotransphobia, transmisogyny, ableism, ageism or classism.\nBe aware of the space you occupy.\nAsk for consent.",
    "linee guida": "📖 LINEE GUIDA AWAREMESS:\n\nLa moderazione è una responsabilità comune.\nChiedere e rispettare i pronomi. Evitare supposizioni. No razzismo, sessismo, omolesbotransfobia, transmisoginia, abilismo, ageismo o classismo.\nSii consapevole dello spazio che occupi.\nChiedi il consenso.",

    "links": "🔗 Useful links:\n- Zine SUICMC 2023: https://www.suicmc23.ch/_app/immutable/assets/VE_FANZINE_TRANSPHOBIA_SEXISM_AND_SUICMC.eff0e991.pdf",
    "link": "🔗 Link utili:\n- Zine SUICMC 2023: https://www.suicmc23.ch/_app/immutable/assets/VE_FANZINE_TRANSPHOBIA_SEXISM_AND_SUICMC.eff0e991.pdf",

    "awareness": "🌍 Awareness means respecting boundaries (yours and others’), understanding privileges, and creating safer spaces together.",
    "consapevolezza": "🌍 Consapevolezza significa rispettare i propri confini e quelli dell* altr*, comprendere i privilegi e costruire insieme spazi più sicuri.",

    "reflection": "❓ Reflection questions (ENG):\n\n"
                 "- How do I react when someone with less privilege criticizes me?\n"
                 "- How often do I interrupt marginalized people?\n"
                 "- Do I educate myself, or do I expect others to do it for me?\n"
                 "- If a friend misgenders someone, can I correct them?\n"
                 "- Do I include quieter voices in discussions?\n"
                 "- Do I check if new or marginalized people feel included?\n",

    "riflessione": "❓ Domande di riflessione (ITA):\n\n"
                   "- Come reagisco quando una persona con meno privilegi mi critica?\n"
                   "- Quanto spesso interrompo persone marginalizzate?\n"
                   "- Mi istruisco da sol* o mi aspetto che lo facciano gli altri?\n"
                   "- Se un* amic* misgendera qualcun*, riesco a correggerl*?\n"
                   "- Includo voci più silenziose nelle discussioni?\n"
                   "- Mi accerto che nuove persone o marginalizzat* si sentano inclus*?\n",
}

# Menu bilingue con riflessione
menu_keyboard = [
    ["📖 Guidelines / Linee guida"],
    ["🔗 Links / Link"],
    ["🌍 Awareness / Consapevolezza"],
    ["❓ Reflection / Riflessione"],
]

reply_markup = ReplyKeyboardMarkup(menu_keyboard, resize_keyboard=True, one_time_keyboard=False)

# /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "👋 Welcome / Benvenut* in *Awaremess Bot*!\n\n"
        "You can choose from the menu below ⬇️ / Puoi scegliere dal menu qui sotto ⬇️",
        reply_markup=reply_markup,
    )

# Risposte
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = update.message.text.lower()

    for key, answer in faq_answers.items():
        if key in text:
            await update.message.reply_text(answer, reply_markup=reply_markup)
            return

    try:
        lang = detect(text)
    except:
        lang = "en"

    if lang == "it":
        await update.message.reply_text("❓ Non ho capito, prova a scegliere dal menu ⬇️", reply_markup=reply_markup)
    else:
        await update.message.reply_text("❓ I didn’t get that, please choose from the menu ⬇️", reply_markup=reply_markup)

# Main
def main() -> None:
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    app.run_polling()

if __name__ == "__main__":
    main()

