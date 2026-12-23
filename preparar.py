#!/usr/bin/env python3
"""Põe uma publicação APROVADA na fila.
Uso: python3 preparar.py REPO ID AAAA-MM-DD legenda.txt pagina1.png [pagina2.png ...]
Cria midia/ID/ com o JPEG do feed e a versão 1080x1920 para Stories.
"""
import json, sys, pathlib
from PIL import Image

repo, pid, dia, legenda, *paginas = sys.argv[1:]
raiz = pathlib.Path(repo)
fila = json.loads((raiz / "fila.json").read_text(encoding="utf-8"))
if any(p["id"] == pid for p in fila["posts"]):
    sys.exit(f"{pid} já está na fila. Nada foi alterado.")
destino = raiz / "midia" / pid
destino.mkdir(parents=True)
imagens, stories = [], []
for n, origem in enumerate(paginas, 1):
    im = Image.open(origem).convert("RGB")
    nome = f"{n:02d}.jpg"
    im.save(destino / nome, quality=92)
    tela = Image.new("RGB", (1080, 1920), "#254566")
    tela.paste(im, (0, (1920 - im.height) // 2))
    tela.save(destino / f"story-{nome}", quality=92)
    imagens.append(nome)
    stories.append(f"story-{nome}")
fila["posts"].append({
    "id": pid, "data_hora": f"{dia}T08:47:00-03:00", "status": "aprovado",
    "imagens": imagens, "stories": stories,
    "legenda": pathlib.Path(legenda).read_text(encoding="utf-8").strip(),
})
(raiz / "fila.json").write_text(json.dumps(fila, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("Na fila:", pid)
