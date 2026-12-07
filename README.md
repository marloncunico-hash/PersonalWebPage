# marloncunico.com — versão de 07/12/2026 (novo escopo: P&D e engenharia de produto)

Site estático para GitHub Pages: `/` (português) e `/en/` (inglês).

## Publicar
1. No repositório do site no GitHub, substitua todo o conteúdo pelos arquivos desta pasta (mantenha `CNAME`).
2. Settings → Pages → Branch `main` / pasta raiz. Conferir *Enforce HTTPS*.
3. Os PDFs em `cv/` são os de 30/10; se quiser, troque pelos CVs de P&D (mesmos nomes de arquivo).
4. Abrir www.marloncunico.com numa janela anônima e testar os três botões de currículo e o WhatsApp.

## Estrutura
- `index.html`, `en/index.html` — páginas (CSS embutido)
- `assets/img/marlon-cunico.jpg` — foto 4:5
- `cv/` — os seis currículos em PDF (executivo, uma página, detalhado; PT e EN)
- `CNAME`, `.nojekyll`, `robots.txt`, `sitemap.xml`

Para editar textos: alterar `gen.py` e rodar `python3 gen.py` (ou editar o HTML direto).
