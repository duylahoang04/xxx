"""Starší AI (Qwen3-30B-A3B, zveřejněná 28. 4. 2025) odhaduje šanci na velký den. Spuštění: python3 velky_den_ai.py OD DO zpravy.jsonl vystup.jsonl model.gguf"""
import json, re, sys
from pathlib import Path

import pandas as pd

# pevná část je první, aby se četla jen jednou (mezipaměť předpony)
ZADANI = """You estimate the chance of a big trading day in the Nasdaq-100 futures.
A BIG day means: the move from the 9:30 New York open to the 16:00 close is at least 1.0% in either direction. Direction does not matter.
Start from the base rate implied by VIX and recent moves. Then ask whether today's events and headlines make a big move after the open more or less likely than usual. News already known before the open is mostly priced in.
Write at most 60 words of reasoning. Finish with one line exactly in this form:
Probability: NN%

Known at 9:20 New York on {den}:
- Big days in the last 250 sessions: {p250:.0%}
- VIX at the previous close: {vix:.1f}
- Overnight move (previous 16:00 close to 9:20 now): {noc:+.2%}
- Open-to-close move size: yesterday {m1:.2%}, average of last 5 days {m5:.2%}, of last 22 days {m22:.2%}
- Scheduled US events today (CPI and NFP at 8:30, FOMC decision at 14:00): {udalost}
- Headlines seen between 8:00 and 9:15:
{titulky}"""


def zadani(r, tit):
    return ZADANI.format(den=f"a {r.name:%A}", p250=float(r.podil250), vix=float(r.vix), noc=float(r.noc), m1=float(r.m1), m5=float(r.m5), m22=float(r.m22),
                         udalost=r.udalost or "none of these", titulky="\n".join("  * " + x for x in tit[:15]) or "  (none)")


def cislo(text):
    m = re.findall(r"Probability:\D{0,4}(\d{1,3}(?:\.\d+)?)\s*%", text)
    return min(max(float(m[-1]) / 100, .01), .99) if m else None


if __name__ == "__main__":
    from llama_cpp import Llama
    od, do, zpr, vyst, model = sys.argv[1:6]
    t = pd.read_csv("/mnt/project-files/data/velky_den/dny.csv", index_col=0, parse_dates=True, keep_default_na=False).loc[od:do]
    z = {(j := json.loads(l))["den"]: j for l in open(zpr)}
    hot = {json.loads(l)["den"] for l in open(vyst)} if Path(vyst).exists() else set()
    ai = Llama(model, n_ctx=2048, n_threads=4, seed=1, verbose=False)
    with open(vyst, "a") as f:
        for d, r in t.iterrows():
            k = f"{d:%Y-%m-%d}"
            if k in hot: continue
            q = f"<|im_start|>user\n{zadani(r, z[k]['titulky'])} /no_think<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n"
            o = ai(q, max_tokens=220, temperature=0.0, stop=["<|im_end|>"])
            x = o["choices"][0]["text"].strip()
            f.write(json.dumps(dict(den=k, p=cislo(x), text=x, tokeny=o["usage"]["prompt_tokens"]), ensure_ascii=False) + "\n"); f.flush()
