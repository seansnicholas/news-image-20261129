# news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/seansnicholas/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/seansnicholas/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A one-page front page summing up the world's news of Sunday, 29 November 2026. An entry for make.fun's "Sum up 29 November's world news in one image" bounty ($100 in USDC).

![The World Today — Sunday, 29 November 2026](assets/entry.png)

## The page

- **Lead story — PP wins Spain.** With about 96% of votes counted, the PP takes 133 seats and Vox 52 — 185 together, past the 176 needed for an absolute majority in the 350-seat Congress. The Socialists (PSOE) take 115. Sánchez concedes and calls Feijóo to congratulate him; Feijóo must now govern with Vox. The count is provisional: early reports at ~92% counted had the PP on 134 and Vox on 53, and one seat could still move — but the PP + Vox majority is not in doubt. Whether Vox takes ministries is not yet decided; no coalition deal has been announced.
- **Around the world** — Italy beat Spain 2-1 in the Davis Cup final in Bologna (Musetti and Vavassori won the deciding doubles 6-2, 7-5) for a fourth straight title; Antonelli won the Qatar Grand Prix by 31 seconds from Russell in a Mercedes one-two, Piastri third; Arsenal twice came back to draw 2-2 with Man City and stay six points clear, after Everton held Liverpool 1-1 in the derby; Netanyahu–Eisenkot unity talks ended without a deal and no further meetings are planned; England won the fourth T20 by seven runs at the SCG — Marsh's 119 in vain — and sealed the series 3-1.

Every story was checked against its event date and time in UTC, not just its publication date — a story published on 29 November that happened on the 28th does not belong on this page. The page was first built in the early hours of 29 November UTC, before the Spanish polls closed, with the lead framed as voting day; it was revised on 30 November UTC with the actual results above. One Davis Cup report (Keir Radnedge) claimed Spain won the final; it was set aside against the ATP Tour, the Associated Press and Sky Sports, which all report Italy 2-1.

## How it was built

1. **Research.** Candidate stories were gathered from several regions and verified against at least two sources each, with event times in UTC.
2. **Two drafts.** Both were laid out in code (Pillow) over the same editorial illustration of voters queueing in Madrid. The drafts were shrunk to 320 px wide and compared; the classic broadsheet draft won — its lead (big illustration + two-line headline) is grasped fastest. The full-size check confirmed every supporting story stays readable.
3. **Determinism.** `main.py` (Python standard library only) copies `assets/entry.png` to `/output/entry.png`. No network, no randomness, no timestamps — running it twice writes identical bytes.

## Run it

```sh
python3 main.py   # writes /output/entry.png (1024x1024, ~338 KB)
```

To rebuild the image from the illustration and the layout code:

```sh
python3 build_frontpage.py   # needs Pillow; writes drafts/ and assets/entry.png
```

## News sources

- Spain election results — The Spain Times (Interior Ministry count): https://sptimes.es/en/elecciones/generales-2026/congreso
- Spain election, Sánchez concedes — Reuters via EFE: https://wtbx.com/2026/11/29/spains-pm-sanchez-concedes-defeat-in-election-efe-reports/
- Spain election live blog — Europe à Contre-Courant: https://europeacontrecourant.eu/en/spanish-elections-2026-live/
- Davis Cup final — ATP Tour: https://www.atptour.com/en/news/spain-italy-davis-cup-2026-final-doubles
- Davis Cup final — AP via theScore: https://www.thescore.com/atp/news/3670194/italy-beats-spain-for-4-th-straight-davis-cup-title
- Qatar GP — Formula 1: https://www.formula1.com/en/latest/article/qatar-lowdown-all-the-key-moments-as-antonelli-triumphs-while-russell-suffers-further-misfortune.1jjkYjXbWCCZLVAGxPCNXB
- Qatar GP — Autosport: https://www.autosport.com/f1/news/f1-qatar-gp-report/10879111/?utm_source=RSS&utm_medium=referral&utm_campaign=RSS-F1&utm_term=News&utm_content=uk
- Everton–Liverpool — Sky Sports: https://www.skysports.com/football/news/13613224/everton-1-1-liverpool-dominik-szoboszlai-scores-stunner-in-merseyside-derby-but-reds-held-to-frustrating-draw
- Arsenal–Man City — Arsenal.com: https://www.arsenal.com/news/report-arsenal-2-2-manchester-city-a2IvN3U8FBtA
- Arsenal–Man City — ManCity.com: https://www.mancity.com/news/mens/arsenal-v-city-november-29-premier-league-match-report-63931564
- Netanyahu–Eisenkot talks — Clash Report: https://clashreport.com/world/articles/netanyahu-eisenkot-unity-talks-no-deal-go6zcwyb6pu
- Netanyahu–Eisenkot talks — AP via Newstro: https://newstro.com/articles/israel-netanyahu-eisenkot-unity-talks-end-without-deal-november-2026.html
- Australia v England T20 — cricket.com.au: https://www.cricket.com.au/news/4616082
- Australia v England T20 — ESPNcricinfo: https://www.cricinfo.com/series/england-in-australia-2026-27-1528677/australia-vs-england-4th-t20i-1528709/match-report

## License

MIT — see [LICENSE](LICENSE).
