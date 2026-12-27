# financas-ptbr

Brazilian Portuguese videos about the stock market: listed companies and their tickers, financial indicators, valuation concepts, the people and organizations of the field. Version 0.4.3, 350 terms: 68 curated by hand and 282 listed companies generated from `fontes/acoes.csv`. It needs transcript-normalizer 0.8.0 or later (`min_engine`), for `match: exact` (D-090). Engines 0.7.x get 0.3.9, kept in `0.3.9/pack.yaml`; older ones get 0.3.7, kept in `0.3.7/pack.yaml`.

| class | terms | examples |
|---|---|---|
| companhia | 299 | CEMIG, CPFL, Taesa, BR Partners; generated: Petrobras, Vale, Axia Energia |
| indicador | 24 | EBITDA, EBIT, EV/EBITDA, dividend yield, preço teto, TIR |
| conceito | 12 | valuation, buy and hold, free float |
| pessoa | 5 | Warren Buffett, Décio Bazin |
| organizacao | 3 | ANEEL, Guepardo |
| sigla | 4 | RAP, DEC, FEC, RI |
| unidade | 2 | bilhão, tri |
| ferramenta | 1 | Ward |

## Where the terms came from

Four videos in Portuguese about stocks listed on B3, each checked line by line against the tool's output. They are the regression fixtures of the engine repository, each with a hand-checked gold file. Below they are videos 1 to 4.

Version history is in the comment at the top of `pack.yaml`.

## The generated companies

From 0.4.0 the listed companies come from `fontes/acoes.csv` (see `fontes/LEIAME.md`), only the rows marked `conferido` and `usar_no_pack=sim`. `tools/gerar_termos.py` writes them into a delimited block at the end of the terms of `pack.yaml`; do not edit that block by hand, fix the CSV and run the generator again, which replaces only the block:

```
uv run --project ../transcript-normalizer python financas-ptbr/tools/gerar_termos.py --relatorio
```

Each generated term is one company (`class: companhia`), named as the CSV's `nome`, with its tickers, old tickers and other names as aliases, and `match: exact` (D-090): it is recognized only where it is written as listed, never by fuzzy, sound, plural or number words, and an old name (`Eletrobras`, `ELET3`) is recognized and left as said. A company the curated part already has is not generated, and the curated term is not touched. A name that is also an ordinary word (`tools/palavras_comuns.txt`) is recognized only in a video where stock-market terms appear (`context:`, D-086), and a short or ordinary single-word name only in its own case (`case_sensitive:`). The misrecognitions of each company are not generated: they come later, as variants seen in real videos.

## How it measures

The table is 0.4.3's, measured with engine 0.8.9. 0.4.2 and 0.4.1 give the same, but for video 4's false positives, 3. Packs 0.3.9 and 0.4.0 give the same counts, column by column: video 1 123 hits and 44 misses, video 3 44 and 1, video 4 105, 14 and 4 false positives, the rest as in the table; the generated companies add recognitions of names spelled out, which leave the text as it was. Against each video's gold file, with engine 0.7.0 for 0.3.9 and engine 0.8.0 (tag v0.8.0) for 0.4.0, which loads it with every check on, `min_engine` included. The ruler is the engine's `evaluate_fixture(fixture, pack)`, with the pack loaded with an empty learned layer (`load_pack(path, learned=Learned())`), so nothing a user taught the tool counts; only what reaches `normalized.txt` is scored (D-048), and pack fit (D-054) is not applied:

| video | rows in scope | hits | misses | false positives | aliases recognized | aliases wrongly substituted |
|---|---|---|---|---|---|---|
| video 1 | 167 | 119 | 48 | 12 | 8 | 0 |
| video 2 | 222 | 168 | 54 | 3 | 37 | 0 |
| video 3 | 45 | 40 | 5 | 2 | 15 | 0 |
| video 4 | 119 | 101 | 18 | 2 | 38 | 0 |

0.4.3 takes in what the reviews of issue #7 taught. None of its forms is in the four videos, so the gold files cannot tell a good one from a bad one. What can is what else a form reaches, since every variant is also compared by similarity: each was tried against the 70,000 most frequent Portuguese words of five letters or more (from the `wordfreq` list, each word alone on its line). With the 14 variants added, the pack corrects no ordinary word it did not correct already. `medida` and `medidas` do get a low mark of EBITDA (three in video 2), which changes nothing in the text and is never asked; over the four videos the low marks go from 237 to 190. Left out: `preeto` (it reaches `prefeito`), `dementores` (`mentores`), `ebígida` (`exigida`) and `Clabinha` (`clarinha`, `cabina`; and it looks like a nickname the speaker does say, not a caption error). They are still guessed and asked about, as before.

Five terms now match only as listed (`match: exact`, D-090), because the fuzzy source reached them from ordinary words: Ártica (`África`), Guepardo (`guardo`), tag along (`tá longe`), Nubank (`no rank`) and market share (`market`). No hit is lost and video 4 has one false positive fewer (26:21, `tá longe`). Of those 70,000 words, the pack corrected 53 and now corrects 31. The cost is that a new garble of these five is no longer guessed.

EV/EBITDA, another indicator, is a term found only by equality, with the variant `EV Bitda`. EBITDA alone, or a garble of it, never becomes EV/EBITDA; `tests/test_financas_ptbr_0_4_3.py` holds that.

0.4.2 adds EBIT, another indicator than EBITDA, which the pack did not have: written, it is recognized and left as it is. In the four videos that is nine recognitions (video 1 at 8:07, 14:25, 19:47 and 19:54; video 2 at 17:40, 20:41, 20:51, 23:16 and 23:23), none scored, and no hit, miss or false positive moves. It is found only by equality, too short for a fuzzy match, and a recognition never changes the text, so out of the domain it can change nothing.

`web ebit` stays a variant of EBITDA. Every checked case of that garble is EBITDA: `web ebita` (video 1, 9:35), `web ebit` (video 1, 17:45) and `web eit` (another video, checked by the margin and the amounts said, which are the company's Adjusted EBITDA in its results release). Taking it out loses the hit at 17:45, and so does a `context:` with `unless_near: [EBIT]`, since the `ebit` inside `web ebit` is itself an EBIT nearby. A video where it stands for EBIT would be a reason to look again.

0.4.1 makes BR Partners match only as written (`match: exact`, D-090): its name, aliases and listed variants, never fuzzy or by sound. On a lesson of 2h40 transcribed locally (another speaker, not a fixture), 0.4.0 applied `aportes` and `portas` as BR Partners 10 times, asked about 5 more (`para trás`, `aportar só`) and marked 93 low; 0.4.1 does none of it. The cost is video 4's two hits that came fuzzily from ordinary words (`portas` 7:07 and `Portes` 9:08, which 0.3.0 kept out as variants, D-032), with one false positive fewer. In the same lesson, `bebida` → EBITDA and `preste` → preço teto were applied too (fuzzy, medium band); the variants that reach them stay: taking out `Ebida` loses a hit in video 1 and `bebida` still reaches EBITDA through another form, and taking out `presteto` loses two hits in video 2. The review's "not this term" keeps them out for whoever answers it. 0.4.1 also takes out four terms tied to channels rather than to the market: a channel's name, a presenter's, a product and a course. The pack is about the field, not about who talks about it. Their gold rows stay in the fixtures and are now misses: 4 in video 1, 4 in video 3 and 2 in video 4. The silence run, on a 3½-minute video from another field (a biologist reacting to a video game, platform caption, 93 lines), with engine 0.8.1: 0.4.0 and 0.4.1 both find 0 of their terms and apply nothing; forced past pack fit, both give corrected 0, recognized 0 and applied, please confirm 0.

Until 0.3.9 this table showed the numbers of 0.3.8 (video 1: 145 hits, video 2: 211). The numbers of 0.3.8 in the next paragraph are kept as they were measured then.

0.3.8 gives OPEX back its variant `Ox`, only in a video where CAPEX appears (D-086): video 1 regains three rows (142 → 145 hits), with false positives unchanged. Out of the domain, forced past pack fit, 0.3.8 changes no text. On a first video from another field (D-035) the one annotation is a recognition (`tir` → TIR) that leaves the text as it was; its `Ox` is the Northeastern `oxe`, and with no CAPEX in the video it is not even proposed. On a second one (D-035), nothing is applied; the words that only sound like BR Partners are asked, never applied (D-060). Pack fit (D-054) finds 15 to 44 of its terms with confidence in the four videos, 1 in the first video from another field and 0 in the second, so the engine would not apply it there at all.

0.4.0, forced past pack fit on that second video and on a third from another field, applies nothing and proposes nothing that 0.3.9 did not; pack fit stays at 0 on both. In the four videos it adds 10 recognitions, none scored: Petrobras, Sanepar, Copel, Light, Axia, B3, and one wrong one that leaves the text as it was, `Vale a pena`. The company Fica is left out of the pack (`usar_no_pack=nao`): at the start of a sentence, `Fica` is an ordinary word.

The table above runs `evaluate_fixture` from the engine repository against this repository's file. `uv run python scripts/measure.py` there measures the copy bundled with the engine instead, which in engine 0.7.0 is still 0.3.8. The decision numbers (D-0xx) point into its `docs/DECISIONS.md`.

## Maintainers

See `MAINTAINERS`.

0.3.9 removes 32 variants that are an ordinary word or phrase, too short, or the same as another term (D-032): CEMIG (`esse amigo`, `me caiu`, `do 100`, `sem amig`, `SEMI`, `CIC`), CPF, `taa`, `arte`, `bit` and `EBA` (EBITDA), `B`, `bit` and `be` (bilhão), `rap` and `rápid` (RAP), `valo`, `TR`, `índia`, `End`, `Word`, `NSS`, `Lu`, `anel`, `deck`, `ESA`, `Roy` and `ROI` (ROE), `ROK`, `Rid`, `Portou` and `partner` (BR Partners). The terms and their aliases stay, and no conditional form takes their place: if one of these garbles comes back, it is added again from a later transcript, with a gold file. The unit rule "number + B/bit/bi/be" is unchanged.
