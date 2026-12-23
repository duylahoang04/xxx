"""AI prognostik pro turnaje Metaculus (jen AI, bez člověka ve smyčce).

Postup u každé otázky: rešerše zpráv → návrh → kritik (nový pohled, vlastní odhad) → závěr. To se udělá 2× a výsledek se zprůměruje.
Základ (načtení otázek, tvary odpovědí, odeslání) je oficiální šablona Metaculus z knihovny forecasting-tools; naše je jen smyčka s kritikem.
Proč kritik: vítěz léta 2026 používal debatu návrh–kritik (https://www.metaculus.com/futureeval/, rozbor sezony z 1. 12. 2026). Není to důkaz, že pomůže nám.

Nastavení jen přes proměnné prostředí (GitHub Secrets/Variables), nikdy v kódu:
  METACULUS_TOKEN, OPENROUTER_API_KEY, ASKNEWS_CLIENT_ID + ASKNEWS_SECRET (nebo ASKNEWS_API_KEY) … tajné klíče
  PROGNOZY_MODEL … model pro návrh i kritika, PROGNOZY_PARSER … levný model na převod textu na čísla
  PROGNOZY_TURNAJE … čárkou oddělené turnaje, PROGNOZY_STROP_USD … strop útraty na jeden běh
Spuštění: python prognozy/bot.py            (nic neodešle, jen vypíše)
          python prognozy/bot.py --odesli   (odešle předpovědi)
"""
import argparse
import asyncio
import os
import sys

POTREBA = ("METACULUS_TOKEN", "OPENROUTER_API_KEY", "PROGNOZY_MODEL", "PROGNOZY_PARSER")

KRITIK = """Jsi nezávislý kritik předpovědí. Dostaneš zadání a návrh jiného prognostika. Pracuj anglicky.
1. Find errors: ignored base rate, wrong time left, wrong units, misread resolution criteria, facts not supported by the research, over- or under-confidence.
2. Do not assume the question has already resolved unless the research says so with a date.
3. Then give your own final answer in exactly the format the task asks for.

=== TASK ===
{zadani}

=== DRAFT ===
{navrh}
"""

ZAVER = """You are the final forecaster. Below is the task, a draft and an independent critique with its own answer.
Weigh both. Accept a correction only if it is supported by the research or by a base rate. If you still disagree with the critic, move part of the way.
Write a short rationale and finish with the final answer in exactly the format the task asks for. State only one final answer.

=== TASK ===
{zadani}

=== DRAFT ===
{navrh}

=== CRITIQUE ===
{kritika}
"""


class SKritikem:
    """Obal kolem modelu: invoke() vrátí text až po kole návrh → kritik → závěr."""

    def __init__(self, model):
        self._m = model

    def __getattr__(self, jmeno):
        return getattr(self._m, jmeno)

    async def invoke(self, zadani):
        navrh = await self._m.invoke(zadani)
        kritika = await self._m.invoke(KRITIK.format(zadani=zadani, navrh=navrh))
        return await self._m.invoke(ZAVER.format(zadani=zadani, navrh=navrh, kritika=kritika))


def postav_bota(odesli=False, llms=None):
    from forecasting_tools import FallTemplateBot2026, GeneralLlm

    class Prognostik(FallTemplateBot2026):
        def get_llm(self, purpose="default", guarantee_type=None):
            m = super().get_llm(purpose, guarantee_type)
            return SKritikem(m) if purpose == "default" and guarantee_type == "llm" else m

    if llms is None:
        ma_zpravy = os.getenv("ASKNEWS_API_KEY") or os.getenv("ASKNEWS_CLIENT_ID")
        model, parser = os.environ["PROGNOZY_MODEL"], os.environ["PROGNOZY_PARSER"]
        llms = {
            "default": GeneralLlm(model=model, timeout=300, allowed_tries=2),
            "researcher": "asknews/news-summaries" if ma_zpravy else GeneralLlm(model=model + ":online", timeout=300, allowed_tries=2),
            "summarizer": parser,
            "parser": parser,
        }
    return Prognostik(
        research_reports_per_question=1,
        predictions_per_research_report=2,
        publish_reports_to_metaculus=odesli,
        skip_previously_forecasted_questions=True,
        enable_summarize_research=False,
        llms=llms,
    )


async def hlavni(odesli):
    from forecasting_tools import MonetaryCostManager

    turnaje = [t.strip() for t in (os.getenv("PROGNOZY_TURNAJE") or "bot-testing-area").split(",") if t.strip()]
    strop = float(os.getenv("PROGNOZY_STROP_USD") or 3)
    bot, chyb, hotovo = postav_bota(odesli), 0, 0
    with MonetaryCostManager(strop) as naklady:
        for t in turnaje:
            for r in await bot.forecast_on_tournament(t, return_exceptions=True):
                if isinstance(r, BaseException):
                    chyb += 1
                    print("CHYBA", t, type(r).__name__, str(r)[:300])
                else:
                    hotovo += 1
                    print("OK", t, r.question.page_url, r.prediction if isinstance(r.prediction, float) else "rozdělení")
        print(f"hotovo {hotovo}, chyb {chyb}, útrata {naklady.current_usage:.2f} USD (strop {strop})")
    return 1 if chyb and not hotovo else 0


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--odesli", action="store_true", help="odeslat předpovědi (jinak jen zkouška)")
    a = p.parse_args()
    chybi = [k for k in POTREBA if not os.getenv(k)]
    if chybi:
        print("Bot není zapnutý, chybí nastavení:", ", ".join(chybi))
        sys.exit(0)
    sys.exit(asyncio.run(hlavni(a.odesli)))
