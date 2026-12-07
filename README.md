# TransferCrypto

Website for **TransferCrypto**, a one-person USDT P2P merchant business on OKX serving customers in Ukraine.

**Live:** [transfercrypto.tech](https://transfercrypto.tech) (Ukrainian, for customers) · [transfercrypto.tech/en/](https://transfercrypto.tech/en/) (English)

![English home page](docs/home-en.png)

## What's on the site

| Page | Ukrainian | English |
|---|---|---|
| Home: key figures, why trade here, reviews, contact | `/` | `/en/` |
| Report: 3 years of sales data with interactive charts and a PDF | `/report/` | `/en/report/` |
| Reviews: 99 customer reviews with comments | `/reviews/` | `/en/reviews/` |

The two languages serve two audiences. The Ukrainian pages are for customers and link straight to the OKX P2P profile. The English pages are for visitors from the EU, where OKX P2P isn't available, so they show a dated screenshot of the profile instead of sending people to a page they can't open.

![Sales report](docs/report-en.png)

## Decisions worth noting

- **No trading on the site.** All trades happen on OKX P2P, where the platform holds the crypto in escrow. The site only informs and links.
- **Privacy by default.** Reviewer names are shortened (`kle***`), bank names are left out, and the report shows order counts and percentages, never volumes in USDT or UAH.
- **Honest numbers.** Every figure names its source and date. The review page says it is a selection, and translated reviews keep the original text underneath.
- **No framework.** Plain HTML and CSS, about 40 lines of JavaScript for chart hover, no tracking. Pages work without JavaScript.
- **Accessible.** Real links and buttons, keyboard-reachable chart bars, a data table behind every chart, `lang` attributes on translated text, and layouts that work at phone width.

<img src="docs/home-ua-mobile.png" width="260" alt="Ukrainian home page on a phone">

## Project structure

```
build.py            generates every page in site/ from the data files
data/reviews.json   reviews: original text, language, English and Ukrainian translation
data/report.json    monthly orders and selling rate, weekday and order-size breakdowns
site/               the deployed website (output of build.py)
  assets/css/       one stylesheet
  assets/js/        chart hover and focus readouts
  assets/img/       icons, share images, profile screenshot
  assets/pdf/       downloadable reports (EN and UA)
docs/               screenshots for this README
```

## Updating

1. Edit `data/reviews.json` or `data/report.json`, or the figures near the top of the page functions in `build.py` (home-page stats, `UPDATED` date).
2. Run `python3 build.py` (Python 3.8+, no packages needed).
3. Commit. Cloudflare Pages redeploys automatically.

## Hosting

Cloudflare Pages, deploying the `site/` folder on every push to `main`. No build step runs on the server: the generated files are committed.

---

TransferCrypto is an independent merchant and is not affiliated with OKX.
