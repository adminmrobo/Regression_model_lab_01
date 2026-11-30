**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 회귀 예측·분석 대회 — 직선 하나에서 회귀의 가족까지

행렬·벡터를 처음 배우는 분을 위한 회귀 해설 시리즈입니다. **초파리 팀**(인턴1 시아 · X1 · X2)과 **주판봇 팀**(인턴2 모아 · 조수 하루 · X3)이 여섯 라운드의 회귀 대회를 벌이고, **박사**가 심판을 봅니다. 모든 라운드에 공통으로 흐르는 생각은 하나, **빗나감(잔차)을 가장 작게, 그리고 정직하게 재기**예요.

| 쪽 | 내용 | 라운드 결과 |
|---|---|---|
| [목차](index.html) | 두 팀, 대회 규칙, 큰 그림, 기호 사전, 원자료에서 바로잡은 곳 | — |
| [파트 1 선 하나 긋기](part1_line.html) | 챕터 1~4: 회귀란, 피어슨·스피어만 상관, 최소제곱, R²·RMSE | 주판봇 승 (최소제곱 19개 : 두 점 잇기 27개) |
| [파트 2 단서 여러 개와 결과표](part2_table.html) | 챕터 5~9: 다중회귀, ŷ = Xβ와 그림자, 결과표(계수·SE·t·p), 수정 R²·AIC, 다중공선성·PCA | 초파리 승 (AIC 선택 5.8만 원 : 단서 10개 9.6만 원) |
| [파트 3 잔차가 하는 말](part3_resid.html) | 챕터 10~14: 잔차 그림, 등분산·정규성·독립, 로그·다항식, 영향점, 심슨의 역설 | 초파리 승 (이차 곡선 8회 : 직선 18회) |
| [파트 4 스스로 찾아 내려가기](part4_learn.html) | 챕터 15~20: 경사 하강, 학습률, SGD, 과적합, 릿지, 라쏘·엘라스틱넷 | 주판봇 승 (학습률 0.5 : 0.03) |
| [파트 5 곡선 모델과 설명](part5_curve.html) | 챕터 21~25: 결정나무, 숲·부스팅, KNN·SVR·신경망, 샤플리 값, SHAP 대 회귀계수·잔차 | 주판봇 승 (부스팅 0.42억 : 직선 0.65억) |
| [파트 6 회귀의 가족](part6_family.html) | 챕터 26~30: 로지스틱, 소프트맥스, 포아송, 분위수, 패널·다층·시계열 | 결승 초파리 승 → **최종 3 : 3** |
| [실전 연습장](practice/index.html) | 아이스크림 가게 · 월세 사무소 · 학습 공장 · 합격 상담실 (미션 12개, 자동 판정) | — |

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 만드는 법
- 문구는 `data/*.py`(파트별 문구, 공통 캐릭터·약어·참고 자료), `python3 build.py`가 HTML을 만듭니다.
- 데이터는 `python3 tools/gen.py assets/data.js`(고정 씨앗의 교육용 예시). 계산은 브라우저가 직접 합니다: `assets/reg.js`(최소제곱·결과표·경사 하강·릿지·라쏘·나무·부스팅·신경망·로지스틱·포아송·분위수·샤플리 값).
- 점검: `python3 tools/verify_numbers.py`(statsmodels·scikit-learn 대조), `python3 tools/check.py`(390·1280px, 콘솔 오류), `python3 tools/test_practice.py`(연습장 미션 판정).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- 지식 색인·꾸러미 원본: `kg/` 폴더. 페르소나 검사: `docs/PERSONA_REVIEW.md`.

## 참고 자료
The Architecture Series 「Types of Regression Models」, DataInterview 「Regression Models」·「Linear Regression」, MLTut 「Regression Models」, @mathemetica 「Logistic & Softmax Regression」, 「Regression Algorithms in Machine Learning」, eeanimation 「Least-Squares Estimation」, 「Spearman Rank Correlation」, 「Multiple Regression Assumption #1 Linearity」, Joshua Salami Peter 「PCA」, Insightforge 「OLS」, Matt Lee 「오늘의 수학적 직관」, James 외 (2013) 등.

숫자는 모두 이 시리즈를 위해 만든 교육용 예시 데이터로 계산했습니다.

글 · 안상선 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (주)M-Robo 대표

---

<a id="en"></a>

# Regression prediction and analysis competition — from one line to the family of regressions

This is a regression explainer series for people learning matrices and vectors for the first time. The **Fruit Fly team** (Intern1 Sia · X1 · X2) and the **AbaBot team** (Intern2 Moa · Assistant Haru · X3) compete in six rounds of regression matches, with the **Doctor** as referee. The one idea running through every round is **make the misses (residuals) as small as possible, and measure them honestly**.

| pages | Content | Round results |
|---|---|---|
| [Contents](index.en.html) | The two teams, match rules, the big picture, a symbol guide, and corrections made to the source material | — |
| [Part 1 Drawing one line](part1_line.en.html) | Chapters 1–4: what regression is, Pearson and Spearman correlation, least squares, R² and RMSE | AbaBot wins (least squares 19 : connect-two-points 27) |
| [Part 2 Many clues and the results table](part2_table.en.html) | Chapters 5–9: multiple regression, ŷ = Xβ and its shadow, the results table (coefficient, SE, t, p), adjusted R² and AIC, multicollinearity and PCA | Fruit Fly wins (AIC selection ₩58,000 : 10 clues ₩96,000) |
| [Part 3 What residuals say](part3_resid.en.html) | Chapters 10–14: residual plots, equal variance, normality, independence, logs and polynomials, influential points, Simpson's paradox | Fruit Fly wins (quadratic curve 8 times : straight line 18 times) |
| [Part 4 Finding the way down by yourself](part4_learn.en.html) | Chapters 15–20: gradient descent, learning rate, SGD, overfitting, ridge, lasso and elastic net | AbaBot wins (learning rate 0.5 : 0.03) |
| [Part 5 Curved models and explanation](part5_curve.en.html) | Chapters 21–25: decision trees, forests and boosting, KNN, SVR and neural networks, Shapley values, SHAP vs regression coefficients and residuals | 주판봇 승 (부스팅 0.42억 : 직선 0.65억) |
| [Part 6 The regression family](part6_family.en.html) | Chapters 26–30: logistic, softmax, Poisson, quantile, panel, multilevel, time series | Final: Fruit Fly wins → **overall 3 : 3** |
| [Practice lab](practice/index.en.html) | Ice cream shop · Rental office · Learning factory · Pass counseling room (12 missions, automatically judged) | — |

## Language

This series is available in the original Korean and six translated editions.

- How to choose: use the 🌐 language selector at the top of the menu, or the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is a supported language, it moves you to that language edition. If you enter through a translated address, it opens as is.
- Add `?lang=en` or similar to the end of the URL to open that language directly.
- Translated files are named in the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | View |
|---|---|---|
| 한국어 | `index.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## How it is built
- The text is in `data/*.py` (per-part text, shared characters, abbreviations, and references). `python3 build.py` generates the HTML.
- Data is generated by `python3 tools/gen.py assets/data.js` (educational examples with a fixed seed). Calculations are done directly in the browser: `assets/reg.js` (least squares, results table, gradient descent, ridge, lasso, trees, boosting, neural networks, logistic, Poisson, quantile, Shapley values).
- Checks: `python3 tools/verify_numbers.py` (compares with statsmodels and scikit-learn), `python3 tools/check.py` (390 and 1280 px, console errors), `python3 tools/test_practice.py` (practice lab mission judging).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Knowledge index and bundle sources: the `kg/` folder. Persona review: `docs/PERSONA_REVIEW.md`.

## References
The Architecture Series "Types of Regression Models", DataInterview "Regression Models" and "Linear Regression", MLTut "Regression Models", @mathemetica "Logistic & Softmax Regression", "Regression Algorithms in Machine Learning", eeanimation "Least-Squares Estimation" and "Spearman Rank Correlation", "Multiple Regression Assumption #1 Linearity", Joshua Salami Peter "PCA", Insightforge "OLS", Matt Lee "Today's Mathematical Intuition", James et al. (2013), and others.

All numbers were calculated from educational example data created for this series.

Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc.

---

<a id="zh"></a>

# 回归预测·分析大赛 — 从一条直线到回归家族

这是一套为初学矩阵与向量的读者准备的回归解说系列。**果蝇队**（实习生1 西娅 · X1 · X2）与**算盘宝队**（实习生2 茉雅 · 助手 Haru · X3）进行六轮回归比赛，**博士**担任裁判。所有回合共通的想法只有一个：**把误差（残差）降到最小，并诚实地衡量它**。

| 页 | 内容 | 各轮结果 |
|---|---|---|
| [目录](index.zh.html) | 两队、比赛规则、整体概览、符号词典，以及原始资料中已修正之处 | — |
| [第 1 部分 画一条线](part1_line.zh.html) | 第 1~4 章：什么是回归、皮尔逊与斯皮尔曼相关、最小二乘、R²·RMSE | 算盘宝胜（最小二乘 19 个：两点连线 27 个） |
| [第 2 部分 多个线索与结果表](part2_table.zh.html) | 第 5~9 章：多元回归、ŷ = Xβ 与影子、结果表（系数·SE·t·p）、调整 R²·AIC、多重共线性·PCA | 果蝇胜（AIC 选择 5.8 万元：10 个线索 9.6 万元） |
| [第 3 部分 残差在说什么](part3_resid.zh.html) | 第 10~14 章：残差图、等方差·正态性·独立性、对数·多项式、影响点、辛普森悖论 | 果蝇胜（二次曲线 8 次：直线 18 次） |
| [第 4 部分 自己找下坡](part4_learn.zh.html) | 第 15~20 章：梯度下降、学习率、SGD、过拟合、岭回归、Lasso·弹性网 | 算盘宝胜（学习率 0.5：0.03） |
| [第 5 部分 曲线模型与解释](part5_curve.zh.html) | 第 21~25 章：决策树、森林·提升、KNN·SVR·神经网络、Shapley 值、SHAP 对回归系数·残差 | 算盘宝胜（提升 0.42 亿：直线 0.65 亿） |
| [第 6 部分 回归家族](part6_family.zh.html) | 第 26~30 章：逻辑回归、softmax、泊松、分位数、面板·多层·时间序列 | 决赛 果蝇胜 → **最终 3 : 3** |
| [实战练习场](practice/index.zh.html) | 冰淇淋店 · 月租事务所 · 学习工厂 · 录取咨询室（12 项任务，自动判定） | — |

## 语言

本系列可以用韩语原版以及 6 种外语版本阅读。

- 选择方法：点击页面最上方菜单中的 🌐 语言选择框，或右下角的 🌐 横幅即可选择。所选语言会被浏览器记住。
- 自动切换：首次进入韩语页面时，若浏览器语言为受支持的语言，会自动切换到该语言版本。若直接打开译文网址，则会照原样打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 制作方法
- 文案位于 `data/*.py`（各部分文案、共通角色·缩写·参考资料），`python3 build.py` 生成 HTML。
- 数据由 `python3 tools/gen.py assets/data.js` 生成（固定种子的教学示例）。计算由浏览器直接完成：`assets/reg.js`（最小二乘·结果表·梯度下降·岭·Lasso·树·提升·神经网络·逻辑·泊松·分位数·Shapley 值）。
- 检查：`python3 tools/verify_numbers.py`（与 statsmodels·scikit-learn 对照），`python3 tools/check.py`（390·1280px，控制台错误），`python3 tools/test_practice.py`（练习场任务判定）。
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- 知识索引·请求包原始文件：`kg/` 文件夹。人物性格检查：`docs/PERSONA_REVIEW.md`。

## 参考资料
The Architecture Series「Types of Regression Models」，DataInterview「Regression Models」「Linear Regression」，MLTut「Regression Models」，@mathemetica「Logistic & Softmax Regression」，「Regression Algorithms in Machine Learning」，eeanimation「Least-Squares Estimation」「Spearman Rank Correlation」「Multiple Regression Assumption #1 Linearity」，Joshua Salami Peter「PCA」，Insightforge「OLS」，Matt Lee「今日的数学直觉」，James 等 (2013) 等。

所有数字均由为本系列专门制作的教学示例数据计算得出。

文 · 安尚善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo 公司 CEO

---

<a id="ja"></a>

# 回帰予測・分析大会 — 一本の直線から回帰の家族まで

行列・ベクトルを初めて学ぶ方のための回帰解説シリーズです。**ショウジョウバエチーム**(インターン1 シア · X1 · X2)と**アバボットチーム**(インターン2 モア · 助手 ハル · X3)が6ラウンドの回帰大会を戦い、**博士**が審判を務めます。すべてのラウンドに共通して流れる考えは一つ、**はずれ(残差)を最も小さく、そして正直に測ること**です。

| ページ | 内容 | ラウンドの結果 |
|---|---|---|
| [目次](index.ja.html) | 二つのチーム、大会のルール、全体像、記号辞典、原データから直したところ | — |
| [パート1 直線を一本引く](part1_line.ja.html) | 第1〜4章: 回帰とは、ピアソン・スピアマンの相関、最小二乗、R²・RMSE | アバボット勝ち (最小二乗19個 : 二点結び27個) |
| [パート2 手がかり複数と結果表](part2_table.ja.html) | 第5〜9章: 重回帰、ŷ = Xβ と影、結果表(係数・SE・t・p)、自由度調整R²・AIC、多重共線性・PCA | ショウジョウバエ勝ち (AIC選択 5.8万円 : 手がかり10個 9.6万円) |
| [パート3 残差が言うこと](part3_resid.ja.html) | 第10〜14章: 残差のグラフ、等分散・正規性・独立、対数・多項式、影響点、シンプソンのパラドックス | ショウジョウバエ勝ち (二次曲線8回 : 直線18回) |
| [パート4 自分で見つけて下る](part4_learn.ja.html) | 第15〜20章: 勾配降下、学習率、SGD、過学習、リッジ、ラッソ・エラスティックネット | アバボット勝ち (学習率0.5 : 0.03) |
| [パート5 曲線モデルと説明](part5_curve.ja.html) | 第21〜25章: 決定木、森・ブースティング、KNN・SVR・ニューラルネット、シャープレイ値、SHAP 対 回帰係数・残差 | アバボット勝ち (ブースティング0.42億 : 直線0.65億) |
| [パート6 回帰の家族](part6_family.ja.html) | 第26〜30章: ロジスティック、ソフトマックス、ポアソン、分位点、パネル・多層・時系列 | 決勝 ショウジョウバエ勝ち → **最終 3 : 3** |
| [実戦演習場](practice/index.ja.html) | アイスクリーム店 · 家賃事務所 · 学習工場 · 合格相談室 (課題12個、自動判定) | — |

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版へ移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 作り方
- 文言は `data/*.py`(パートごとの文言、共通のキャラクター・略語・参考資料)に書き、`python3 build.py` がHTMLを作ります。
- データは `python3 tools/gen.py assets/data.js`(固定の種による教育用の例)。計算はブラウザが直接行います: `assets/reg.js`(最小二乗・結果表・勾配降下・リッジ・ラッソ・木・ブースティング・ニューラルネット・ロジスティック・ポアソン・分位点・シャープレイ値)。
- 点検: `python3 tools/verify_numbers.py`(statsmodels・scikit-learnと照合)、`python3 tools/check.py`(390・1280px、コンソールエラー)、`python3 tools/test_practice.py`(演習場の課題判定)。
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- 知識索引・依頼の束の原本: `kg/` フォルダ。ペルソナ検査: `docs/PERSONA_REVIEW.md`。

## 参考資料
The Architecture Series 「Types of Regression Models」、DataInterview 「Regression Models」・「Linear Regression」、MLTut 「Regression Models」、@mathemetica 「Logistic & Softmax Regression」、「Regression Algorithms in Machine Learning」、eeanimation 「Least-Squares Estimation」、「Spearman Rank Correlation」、「Multiple Regression Assumption #1 Linearity」、Joshua Salami Peter 「PCA」、Insightforge 「OLS」、Matt Lee 「今日の数学的直観」、James ら (2013) など。

数字はすべてこのシリーズのために作った教育用の例データで計算しました。

文 · 安相善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (株)M-Robo 代表

---

<a id="uz"></a>

# Regressiya bashorat va tahlil musobaqasi — bitta toʻgʻri chiziqdan regressiya oilasigacha

Matritsa va vektorlarni yangi oʻrganayotganlar uchun regressiya izohlar seriyasi. **Pashsha jamoasi** (stajyor 1 Sia · X1 · X2) va **AbaBot jamoasi** (stajyor 2 Moa · yordamchi Haru · X3) oltita raundli regressiya musobaqasida bellashadi, **doktor** hakam. Barcha raundlarda bir xil gʻoya: **xatoni (qoldiqni) eng kichik qilish va uni halol oʻlchash**.

| bet | Mazmun | Raund natijalari |
|---|---|---|
| [Mundarija](index.uz.html) | Ikki jamoa, musobaqa qoidalari, umumiy manzara, belgilar lugʻati, asl maʼlumotda tuzatilgan joylar | — |
| [1-qism Bitta chiziq chizish](part1_line.uz.html) | 1–4-boblar: regressiya nima, Pirson va Spirmen korrelyatsiyasi, eng kichik kvadratlar, R²·RMSE | AbaBot gʻolib (eng kichik kvadratlar 19 ta : ikki nuqta bogʻlash 27 ta) |
| [2-qism Bir nechta belgi va natijalar jadvali](part2_table.uz.html) | 5–9-boblar: koʻp oʻlchovli regressiya, ŷ = Xβ va soya, natijalar jadvali (koeffitsient·SE·t·p), tuzatilgan R²·AIC, multikollinearlik·PCA | Pashsha gʻolib (AIC tanlash 5,8 ming som : 10 ta belgi 9,6 ming som) |
| [3-qism Qoldiqlar nima deydi](part3_resid.uz.html) | 10–14-boblar: qoldiq grafiklari, dispersiya·normallik·mustaqillik, log·koʻphad, taʼsirchan nuqtalar, Simpson paradoksi | Pashsha gʻolib (ikkinchi darajali egri 8 marta : toʻgʻri chiziq 18 marta) |
| [4-qism Oʻzi topib pastga tushish](part4_learn.uz.html) | 15–20-boblar: gradient tushish, oʻrganish tezligi, SGD, haddan tashqari moslashish, ridge, lasso·elastic net | AbaBot gʻolib (oʻrganish tezligi 0,5 : 0,03) |
| [5-qism Egri modellar va tushuntirish](part5_curve.uz.html) | 21–25-boblar: qaror daraxti, oʻrmon·kuchaytirish, KNN·SVR·neyron tarmoq, Shapley qiymati, SHAP va regressiya koeffitsienti·qoldiq | 주판봇 승 (부스팅 0.42억 : 직선 0.65억) |
| [6-qism Regressiya oilasi](part6_family.uz.html) | 26–30-boblar: logistik, softmax, Puasson, kvantil, panel·koʻp darajali·vaqt qatori | Final: Pashsha gʻolib → **yakuniy 3 : 3** |
| [Amaliyot maydoni](practice/index.uz.html) | Muzqaymoq doʻkoni · Ijara idorasi · Oʻquv fabrikasi · Qabul maslahat xonasi (12 ta vazifa, avtomatik hakamlik) | — |

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilidagi versiyada koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash katagi yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi kirganingizda brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi versiyaga oʻtiladi. Tarjima manzili orqali kirsangiz, shu holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Qanday yasaladi
- Matnlar `data/*.py` (qismlar matni, umumiy belgilar·qisqartmalar·manbalar), `python3 build.py` esa HTML yasaydi.
- Maʼlumot: `python3 tools/gen.py assets/data.js` (doimiy urugʻli oʻquv misoli). Hisob-kitobni brauzer oʻzi bajaradi: `assets/reg.js` (eng kichik kvadratlar, natijalar jadvali, gradient tushish, ridge, lasso, daraxt, kuchaytirish, neyron tarmoq, logistik, Puasson, kvantil, Shapley qiymati).
- Tekshiruv: `python3 tools/verify_numbers.py` (statsmodels·scikit-learn bilan solishtirish), `python3 tools/check.py` (390·1280px, konsol xatolari), `python3 tools/test_practice.py` (amaliyot vazifalari hakamligi).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Bilimlar indeksi va soʻrov manbasi: `kg/` papkasi. Persona tekshiruvi: `docs/PERSONA_REVIEW.md`.

## Manbalar
The Architecture Series «Types of Regression Models», DataInterview «Regression Models»·«Linear Regression», MLTut «Regression Models», @mathemetica «Logistic & Softmax Regression», «Regression Algorithms in Machine Learning», eeanimation «Least-Squares Estimation», «Spearman Rank Correlation», «Multiple Regression Assumption #1 Linearity», Joshua Salami Peter «PCA», Insightforge «OLS», Matt Lee «Bugungi matematik intuitsiya», James va boshqalar (2013) va boshqalar.

Barcha raqamlar bu seriya uchun yaratilgan oʻquv misol maʼlumotlari bilan hisoblangan.

Muallif: Anisulin (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari

---

<a id="ru"></a>

# Конкурс регрессий и анализа — от одной прямой до семейства регрессий

Серия объяснений регрессии для тех, кто впервые встречается с матрицами и векторами. **Команда Дрозофилы** (стажёр Сия · X1 · X2) и **команда АбаБота** (стажёр Моа · ассистент Хару · X3) проводят шесть раундов конкурса регрессий, а **Доктор** судит. Общая мысль всех раундов одна: **сделать ошибку (остатки) как можно меньше и измерять её честно**.

| стр. | Содержание | Итоги раундов |
|---|---|---|
| [Оглавление](index.ru.html) | Две команды, правила конкурса, общая картина, словарь обозначений, исправления по исходным данным | — |
| [Часть 1 Проводим одну линию](part1_line.ru.html) | Главы 1~4: что такое регрессия, корреляции Пирсона и Спирмена, МНК, R² и RMSE | Победил АбаБот (МНК 19 : соединение двух точек 27) |
| [Часть 2 Много признаков и таблица результатов](part2_table.ru.html) | Главы 5~9: множественная регрессия, ŷ = Xβ и тень, таблица результатов (коэффициенты·SE·t·p), скорректированный R²·AIC, мультиколлинеарность·PCA | Победа дрозофилы (выбор по AIC 5,8 тыс. вон : 10 признаков 9,6 тыс. вон) |
| [Часть 3 Что говорят остатки](part3_resid.ru.html) | Главы 10~14: график остатков, гомоскедастичность·нормальность·независимость, логарифм и полиномы, выбросы, парадокс Симпсона | Победила дрозофила (квадратичная кривая 8 раз : прямая 18 раз) |
| [Часть 4 Спускаемся, находя сами](part4_learn.ru.html) | Главы 15~20: спуск по градиенту, скорость обучения, SGD, переобучение, гребень, лассо·эластичная сеть | Победил АбаБот (скорость обучения 0.5 : 0.03) |
| [Часть 5 Кривые модели и объяснения](part5_curve.ru.html) | Главы 21~25: деревья решений, лес·бустинг, KNN·SVR·нейросети, значения Шепли, SHAP против коэффициентов и остатков | 주판봇 승 (부스팅 0.42억 : 직선 0.65억) |
| [Часть 6 Семейство регрессий](part6_family.ru.html) | Главы 26~30: логистическая, софтмакс, пуассон, квантили, панельная·многоуровневая·временной ряд | Финал: победила дрозофила → **итог 3 : 3** |
| [Полигон практики](practice/index.ru.html) | Магазин мороженого · агентство аренды · фабрика обучения · консультация о поступлении (12 миссий, автоматическая проверка) | — |

## Язык

Серия доступна на корейском оригинале и на шести иностранных языках.

- Как выбрать: в верхнем меню выберите язык или нажмите 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы зашли по адресу перевода, страница откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте к адресу `?lang=en` и т. п.
- Файлы языковых версий имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Как собрать
- Тексты лежат в `data/*.py` (по частям, общие персонажи·сокращения·источники), `python3 build.py` создаёт HTML.
- Данные: `python3 tools/gen.py assets/data.js` (учебные примеры с фиксированным зерном). Вычисления выполняет браузер: `assets/reg.js` (МНК·таблица результатов·спуск по градиенту·гребень·лассо·деревья·бустинг·нейросети·логистическая·пуассон·квантили·значения Шепли).
- Проверка: `python3 tools/verify_numbers.py` (сверка со statsmodels·scikit-learn), `python3 tools/check.py` (390·1280px, ошибки консоли), `python3 tools/test_practice.py` (проверка миссий полигона).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Исходники индекса знаний и пакетов запросов: папка `kg/`. Проверка персонажей: `docs/PERSONA_REVIEW.md`.

## Источники
The Architecture Series «Types of Regression Models», DataInterview «Regression Models» и «Linear Regression», MLTut «Regression Models», @mathemetica «Logistic & Softmax Regression», «Regression Algorithms in Machine Learning», eeanimation «Least-Squares Estimation», «Spearman Rank Correlation», «Multiple Regression Assumption #1 Linearity», Joshua Salami Peter «PCA», Insightforge «OLS», Matt Lee «Математическая интуиция дня», James и др. (2013) и другие.

Все числа рассчитаны по учебным данным, созданным специально для этой серии.

Автор — Ан Сансун (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo

---

<a id="vi"></a>

# Giải đấu hồi quy dự đoán·phân tích — Từ một đường thẳng đến cả gia đình hồi quy

Đây là loạt giải thích hồi quy dành cho người mới học ma trận và vectơ. **Đội Ruồi giấm** (thực tập sinh 1 Sia · X1 · X2) và **đội AbaBot** (thực tập sinh 2 Moa · trợ lý Haru · X3) thi đấu sáu vòng hồi quy, còn **Tiến sĩ** làm trọng tài. Ý tưởng xuyên suốt mọi vòng chỉ có một: **làm cho sai lệch (phần dư) nhỏ nhất, và đo đạc một cách trung thực**.

| trang | Nội dung | Kết quả các vòng |
|---|---|---|
| [Mục lục](index.vi.html) | Hai đội, luật thi đấu, bức tranh tổng thể, bảng ký hiệu, và các chỗ đã sửa theo dữ liệu gốc | — |
| [Phần 1 Kẻ một đường thẳng](part1_line.vi.html) | Chương 1~4: Hồi quy là gì, tương quan Pearson·Spearman, bình phương tối thiểu, R²·RMSE | AbaBot thắng (bình phương tối thiểu 19 : nối hai điểm 27) |
| [Phần 2 Nhiều tín hiệu và bảng kết quả](part2_table.vi.html) | Chương 5~9: Hồi quy đa biến, ŷ = Xβ và bóng, bảng kết quả (hệ số·SE·t·p), R² hiệu chỉnh·AIC, đa cộng tuyến·PCA | 초파리 승 (AIC 선택 5.8만 원 : 단서 10개 9.6만 원) |
| [Phần 3 Phần dư nói gì](part3_resid.vi.html) | Chương 10~14: Biểu đồ phần dư, đồng phương sai·chuẩn·độc lập, log·đa thức, điểm ảnh hưởng, nghịch lý Simpson | Ruồi giấm thắng (đường cong bậc hai 8 lần : đường thẳng 18 lần) |
| [Phần 4 Tự tìm đường xuống dốc](part4_learn.vi.html) | Chương 15~20: Hạ gradient, tốc độ học, SGD, quá khớp, ridge, lasso·elastic net | AbaBot thắng (tốc độ học 0,5 : 0,03) |
| [Phần 5 Mô hình đường cong và giải thích](part5_curve.vi.html) | Chương 21~25: Cây quyết định, rừng·boosting, KNN·SVR·mạng nơ-ron, giá trị Shapley, SHAP so với hệ số hồi quy·phần dư | 주판봇 승 (부스팅 0.42억 : 직선 0.65억) |
| [Phần 6 Gia đình hồi quy](part6_family.vi.html) | Chương 26~30: Logistic, softmax, Poisson, phân vị, bảng·đa tầng·chuỗi thời gian | Chung kết: Ruồi giấm thắng → **chung cuộc 3 : 3** |
| [Phòng thực hành](practice/index.vi.html) | Quán kem · Văn phòng cho thuê · Nhà máy học · Phòng tư vấn đỗ (12 nhiệm vụ, tự chấm điểm) | — |

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: Dùng hộp 🌐 chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trong trình duyệt.
- Tự động chuyển: Khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Cách tạo
- Văn bản nằm trong `data/*.py` (lời thoại theo phần, nhân vật chung, viết tắt, tài liệu tham khảo), và `python3 build.py` tạo ra HTML.
- Dữ liệu tạo bằng `python3 tools/gen.py assets/data.js` (ví dụ giáo dục với hạt giống cố định). Việc tính toán do trình duyệt thực hiện: `assets/reg.js` (bình phương tối thiểu·bảng kết quả·hạ gradient·ridge·lasso·cây·boosting·mạng nơ-ron·logistic·Poisson·phân vị·giá trị Shapley).
- Kiểm tra: `python3 tools/verify_numbers.py` (đối chiếu với statsmodels·scikit-learn), `python3 tools/check.py` (390·1280px, lỗi console), `python3 tools/test_practice.py` (chấm nhiệm vụ phòng thực hành).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Chỉ mục tri thức và bản gốc gói yêu cầu: thư mục `kg/`. Kiểm tra nhân vật: `docs/PERSONA_REVIEW.md`.

## Tài liệu tham khảo
The Architecture Series 「Types of Regression Models」, DataInterview 「Regression Models」·「Linear Regression」, MLTut 「Regression Models」, @mathemetica 「Logistic & Softmax Regression」, 「Regression Algorithms in Machine Learning」, eeanimation 「Least-Squares Estimation」, 「Spearman Rank Correlation」, 「Multiple Regression Assumption #1 Linearity」, Joshua Salami Peter 「PCA」, Insightforge 「OLS」, Matt Lee 「Trực giác toán học hôm nay」, James và cộng sự (2013), v.v.

Mọi con số được tính từ dữ liệu ví dụ giáo dục do chính loạt bài này tạo ra.

Nội dung · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo

---

<a id="en"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Regression prediction and analysis competition — from one line to the family of regressions

This is a regression explainer series for people learning matrices and vectors for the first time. The **Fruit Fly team** (Intern1 Sia · X1 · X2) and the **AbaBot team** (Intern2 Moa · Assistant Haru · X3) compete in six rounds of regression matches, with the **Doctor** as referee. The one idea running through every round is **make the misses (residuals) as small as possible, and measure them honestly**.

| pages | Content | Round results |
|---|---|---|
| [Contents](index.en.html) | The two teams, match rules, the big picture, a symbol guide, and corrections made to the source material | — |
| [Part 1 Drawing one line](part1_line.en.html) | Chapters 1–4: what regression is, Pearson and Spearman correlation, least squares, R² and RMSE | AbaBot wins (least squares 19 : connect-two-points 27) |
| [Part 2 Many clues and the results table](part2_table.en.html) | Chapters 5–9: multiple regression, ŷ = Xβ and its shadow, the results table (coefficient, SE, t, p), adjusted R² and AIC, multicollinearity and PCA | Fruit Fly wins (AIC selection ₩58,000 : 10 clues ₩96,000) |
| [Part 3 What residuals say](part3_resid.en.html) | Chapters 10–14: residual plots, equal variance, normality, independence, logs and polynomials, influential points, Simpson's paradox | Fruit Fly wins (quadratic curve 8 times : straight line 18 times) |
| [Part 4 Finding the way down by yourself](part4_learn.en.html) | Chapters 15–20: gradient descent, learning rate, SGD, overfitting, ridge, lasso and elastic net | AbaBot wins (learning rate 0.5 : 0.03) |
| [Part 5 Curved models and explanation](part5_curve.en.html) | Chapters 21–25: decision trees, forests and boosting, KNN, SVR and neural networks, Shapley values, SHAP vs regression coefficients and residuals | 주판봇 승 (부스팅 0.42억 : 직선 0.65억) |
| [Part 6 The regression family](part6_family.en.html) | Chapters 26–30: logistic, softmax, Poisson, quantile, panel, multilevel, time series | Final: Fruit Fly wins → **overall 3 : 3** |
| [Practice lab](practice/index.en.html) | Ice cream shop · Rental office · Learning factory · Pass counseling room (12 missions, automatically judged) | — |

## Language

This series is available in the original Korean and six translated editions.

- How to choose: use the 🌐 language selector at the top of the menu, or the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is a supported language, it moves you to that language edition. If you enter through a translated address, it opens as is.
- Add `?lang=en` or similar to the end of the URL to open that language directly.
- Translated files are named in the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | View |
|---|---|---|
| 한국어 | `index.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## How it is built
- The text is in `data/*.py` (per-part text, shared characters, abbreviations, and references). `python3 build.py` generates the HTML.
- Data is generated by `python3 tools/gen.py assets/data.js` (educational examples with a fixed seed). Calculations are done directly in the browser: `assets/reg.js` (least squares, results table, gradient descent, ridge, lasso, trees, boosting, neural networks, logistic, Poisson, quantile, Shapley values).
- Checks: `python3 tools/verify_numbers.py` (compares with statsmodels and scikit-learn), `python3 tools/check.py` (390 and 1280 px, console errors), `python3 tools/test_practice.py` (practice lab mission judging).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Knowledge index and bundle sources: the `kg/` folder. Persona review: `docs/PERSONA_REVIEW.md`.

## References
The Architecture Series "Types of Regression Models", DataInterview "Regression Models" and "Linear Regression", MLTut "Regression Models", @mathemetica "Logistic & Softmax Regression", "Regression Algorithms in Machine Learning", eeanimation "Least-Squares Estimation" and "Spearman Rank Correlation", "Multiple Regression Assumption #1 Linearity", Joshua Salami Peter "PCA", Insightforge "OLS", Matt Lee "Today's Mathematical Intuition", James et al. (2013), and others.

All numbers were calculated from educational example data created for this series.

Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc.

---

<a id="en"></a>

# Regression prediction and analysis competition — from one line to the family of regressions

This is a regression explainer series for people learning matrices and vectors for the first time. The **Fruit Fly team** (Intern1 Sia · X1 · X2) and the **AbaBot team** (Intern2 Moa · Assistant Haru · X3) compete in six rounds of regression matches, with the **Doctor** as referee. The one idea running through every round is **make the misses (residuals) as small as possible, and measure them honestly**.

| pages | Content | Round results |
|---|---|---|
| [Contents](index.en.html) | The two teams, match rules, the big picture, a symbol guide, and corrections made to the source material | — |
| [Part 1 Drawing one line](part1_line.en.html) | Chapters 1–4: what regression is, Pearson and Spearman correlation, least squares, R² and RMSE | AbaBot wins (least squares 19 : connect-two-points 27) |
| [Part 2 Many clues and the results table](part2_table.en.html) | Chapters 5–9: multiple regression, ŷ = Xβ and its shadow, the results table (coefficient, SE, t, p), adjusted R² and AIC, multicollinearity and PCA | Fruit Fly wins (AIC selection ₩58,000 : 10 clues ₩96,000) |
| [Part 3 What residuals say](part3_resid.en.html) | Chapters 10–14: residual plots, equal variance, normality, independence, logs and polynomials, influential points, Simpson's paradox | Fruit Fly wins (quadratic curve 8 times : straight line 18 times) |
| [Part 4 Finding the way down by yourself](part4_learn.en.html) | Chapters 15–20: gradient descent, learning rate, SGD, overfitting, ridge, lasso and elastic net | AbaBot wins (learning rate 0.5 : 0.03) |
| [Part 5 Curved models and explanation](part5_curve.en.html) | Chapters 21–25: decision trees, forests and boosting, KNN, SVR and neural networks, Shapley values, SHAP vs regression coefficients and residuals | 주판봇 승 (부스팅 0.42억 : 직선 0.65억) |
| [Part 6 The regression family](part6_family.en.html) | Chapters 26–30: logistic, softmax, Poisson, quantile, panel, multilevel, time series | Final: Fruit Fly wins → **overall 3 : 3** |
| [Practice lab](practice/index.en.html) | Ice cream shop · Rental office · Learning factory · Pass counseling room (12 missions, automatically judged) | — |

## Language

This series is available in the original Korean and six translated editions.

- How to choose: use the 🌐 language selector at the top of the menu, or the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is a supported language, it moves you to that language edition. If you enter through a translated address, it opens as is.
- Add `?lang=en` or similar to the end of the URL to open that language directly.
- Translated files are named in the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | View |
|---|---|---|
| 한국어 | `index.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## How it is built
- The text is in `data/*.py` (per-part text, shared characters, abbreviations, and references). `python3 build.py` generates the HTML.
- Data is generated by `python3 tools/gen.py assets/data.js` (educational examples with a fixed seed). Calculations are done directly in the browser: `assets/reg.js` (least squares, results table, gradient descent, ridge, lasso, trees, boosting, neural networks, logistic, Poisson, quantile, Shapley values).
- Checks: `python3 tools/verify_numbers.py` (compares with statsmodels and scikit-learn), `python3 tools/check.py` (390 and 1280 px, console errors), `python3 tools/test_practice.py` (practice lab mission judging).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Knowledge index and bundle sources: the `kg/` folder. Persona review: `docs/PERSONA_REVIEW.md`.

## References
The Architecture Series "Types of Regression Models", DataInterview "Regression Models" and "Linear Regression", MLTut "Regression Models", @mathemetica "Logistic & Softmax Regression", "Regression Algorithms in Machine Learning", eeanimation "Least-Squares Estimation" and "Spearman Rank Correlation", "Multiple Regression Assumption #1 Linearity", Joshua Salami Peter "PCA", Insightforge "OLS", Matt Lee "Today's Mathematical Intuition", James et al. (2013), and others.

All numbers were calculated from educational example data created for this series.

Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc.

---

<a id="zh"></a>

# 回归预测·分析大赛 — 从一条直线到回归家族

这是一套为初学矩阵与向量的读者准备的回归解说系列。**果蝇队**（实习生1 西娅 · X1 · X2）与**算盘宝队**（实习生2 茉雅 · 助手 Haru · X3）进行六轮回归比赛，**博士**担任裁判。所有回合共通的想法只有一个：**把误差（残差）降到最小，并诚实地衡量它**。

| 页 | 内容 | 各轮结果 |
|---|---|---|
| [目录](index.zh.html) | 两队、比赛规则、整体概览、符号词典，以及原始资料中已修正之处 | — |
| [第 1 部分 画一条线](part1_line.zh.html) | 第 1~4 章：什么是回归、皮尔逊与斯皮尔曼相关、最小二乘、R²·RMSE | 算盘宝胜（最小二乘 19 个：两点连线 27 个） |
| [第 2 部分 多个线索与结果表](part2_table.zh.html) | 第 5~9 章：多元回归、ŷ = Xβ 与影子、结果表（系数·SE·t·p）、调整 R²·AIC、多重共线性·PCA | 果蝇胜（AIC 选择 5.8 万元：10 个线索 9.6 万元） |
| [第 3 部分 残差在说什么](part3_resid.zh.html) | 第 10~14 章：残差图、等方差·正态性·独立性、对数·多项式、影响点、辛普森悖论 | 果蝇胜（二次曲线 8 次：直线 18 次） |
| [第 4 部分 自己找下坡](part4_learn.zh.html) | 第 15~20 章：梯度下降、学习率、SGD、过拟合、岭回归、Lasso·弹性网 | 算盘宝胜（学习率 0.5：0.03） |
| [第 5 部分 曲线模型与解释](part5_curve.zh.html) | 第 21~25 章：决策树、森林·提升、KNN·SVR·神经网络、Shapley 值、SHAP 对回归系数·残差 | 算盘宝胜（提升 0.42 亿：直线 0.65 亿） |
| [第 6 部分 回归家族](part6_family.zh.html) | 第 26~30 章：逻辑回归、softmax、泊松、分位数、面板·多层·时间序列 | 决赛 果蝇胜 → **最终 3 : 3** |
| [实战练习场](practice/index.zh.html) | 冰淇淋店 · 月租事务所 · 学习工厂 · 录取咨询室（12 项任务，自动判定） | — |

## 语言

本系列可以用韩语原版以及 6 种外语版本阅读。

- 选择方法：点击页面最上方菜单中的 🌐 语言选择框，或右下角的 🌐 横幅即可选择。所选语言会被浏览器记住。
- 自动切换：首次进入韩语页面时，若浏览器语言为受支持的语言，会自动切换到该语言版本。若直接打开译文网址，则会照原样打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 制作方法
- 文案位于 `data/*.py`（各部分文案、共通角色·缩写·参考资料），`python3 build.py` 生成 HTML。
- 数据由 `python3 tools/gen.py assets/data.js` 生成（固定种子的教学示例）。计算由浏览器直接完成：`assets/reg.js`（最小二乘·结果表·梯度下降·岭·Lasso·树·提升·神经网络·逻辑·泊松·分位数·Shapley 值）。
- 检查：`python3 tools/verify_numbers.py`（与 statsmodels·scikit-learn 对照），`python3 tools/check.py`（390·1280px，控制台错误），`python3 tools/test_practice.py`（练习场任务判定）。
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- 知识索引·请求包原始文件：`kg/` 文件夹。人物性格检查：`docs/PERSONA_REVIEW.md`。

## 参考资料
The Architecture Series「Types of Regression Models」，DataInterview「Regression Models」「Linear Regression」，MLTut「Regression Models」，@mathemetica「Logistic & Softmax Regression」，「Regression Algorithms in Machine Learning」，eeanimation「Least-Squares Estimation」「Spearman Rank Correlation」「Multiple Regression Assumption #1 Linearity」，Joshua Salami Peter「PCA」，Insightforge「OLS」，Matt Lee「今日的数学直觉」，James 等 (2013) 等。

所有数字均由为本系列专门制作的教学示例数据计算得出。

文 · 安尚善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo 公司 CEO

---

<a id="ja"></a>

# 回帰予測・分析大会 — 一本の直線から回帰の家族まで

行列・ベクトルを初めて学ぶ方のための回帰解説シリーズです。**ショウジョウバエチーム**(インターン1 シア · X1 · X2)と**アバボットチーム**(インターン2 モア · 助手 ハル · X3)が6ラウンドの回帰大会を戦い、**博士**が審判を務めます。すべてのラウンドに共通して流れる考えは一つ、**はずれ(残差)を最も小さく、そして正直に測ること**です。

| ページ | 内容 | ラウンドの結果 |
|---|---|---|
| [目次](index.ja.html) | 二つのチーム、大会のルール、全体像、記号辞典、原データから直したところ | — |
| [パート1 直線を一本引く](part1_line.ja.html) | 第1〜4章: 回帰とは、ピアソン・スピアマンの相関、最小二乗、R²・RMSE | アバボット勝ち (最小二乗19個 : 二点結び27個) |
| [パート2 手がかり複数と結果表](part2_table.ja.html) | 第5〜9章: 重回帰、ŷ = Xβ と影、結果表(係数・SE・t・p)、自由度調整R²・AIC、多重共線性・PCA | ショウジョウバエ勝ち (AIC選択 5.8万円 : 手がかり10個 9.6万円) |
| [パート3 残差が言うこと](part3_resid.ja.html) | 第10〜14章: 残差のグラフ、等分散・正規性・独立、対数・多項式、影響点、シンプソンのパラドックス | ショウジョウバエ勝ち (二次曲線8回 : 直線18回) |
| [パート4 自分で見つけて下る](part4_learn.ja.html) | 第15〜20章: 勾配降下、学習率、SGD、過学習、リッジ、ラッソ・エラスティックネット | アバボット勝ち (学習率0.5 : 0.03) |
| [パート5 曲線モデルと説明](part5_curve.ja.html) | 第21〜25章: 決定木、森・ブースティング、KNN・SVR・ニューラルネット、シャープレイ値、SHAP 対 回帰係数・残差 | アバボット勝ち (ブースティング0.42億 : 直線0.65億) |
| [パート6 回帰の家族](part6_family.ja.html) | 第26〜30章: ロジスティック、ソフトマックス、ポアソン、分位点、パネル・多層・時系列 | 決勝 ショウジョウバエ勝ち → **最終 3 : 3** |
| [実戦演習場](practice/index.ja.html) | アイスクリーム店 · 家賃事務所 · 学習工場 · 合格相談室 (課題12個、自動判定) | — |

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版へ移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 作り方
- 文言は `data/*.py`(パートごとの文言、共通のキャラクター・略語・参考資料)に書き、`python3 build.py` がHTMLを作ります。
- データは `python3 tools/gen.py assets/data.js`(固定の種による教育用の例)。計算はブラウザが直接行います: `assets/reg.js`(最小二乗・結果表・勾配降下・リッジ・ラッソ・木・ブースティング・ニューラルネット・ロジスティック・ポアソン・分位点・シャープレイ値)。
- 点検: `python3 tools/verify_numbers.py`(statsmodels・scikit-learnと照合)、`python3 tools/check.py`(390・1280px、コンソールエラー)、`python3 tools/test_practice.py`(演習場の課題判定)。
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- 知識索引・依頼の束の原本: `kg/` フォルダ。ペルソナ検査: `docs/PERSONA_REVIEW.md`。

## 参考資料
The Architecture Series 「Types of Regression Models」、DataInterview 「Regression Models」・「Linear Regression」、MLTut 「Regression Models」、@mathemetica 「Logistic & Softmax Regression」、「Regression Algorithms in Machine Learning」、eeanimation 「Least-Squares Estimation」、「Spearman Rank Correlation」、「Multiple Regression Assumption #1 Linearity」、Joshua Salami Peter 「PCA」、Insightforge 「OLS」、Matt Lee 「今日の数学的直観」、James ら (2013) など。

数字はすべてこのシリーズのために作った教育用の例データで計算しました。

文 · 安相善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (株)M-Robo 代表

---

<a id="uz"></a>

# Regressiya bashorat va tahlil musobaqasi — bitta toʻgʻri chiziqdan regressiya oilasigacha

Matritsa va vektorlarni yangi oʻrganayotganlar uchun regressiya izohlar seriyasi. **Pashsha jamoasi** (stajyor 1 Sia · X1 · X2) va **AbaBot jamoasi** (stajyor 2 Moa · yordamchi Haru · X3) oltita raundli regressiya musobaqasida bellashadi, **doktor** hakam. Barcha raundlarda bir xil gʻoya: **xatoni (qoldiqni) eng kichik qilish va uni halol oʻlchash**.

| bet | Mazmun | Raund natijalari |
|---|---|---|
| [Mundarija](index.uz.html) | Ikki jamoa, musobaqa qoidalari, umumiy manzara, belgilar lugʻati, asl maʼlumotda tuzatilgan joylar | — |
| [1-qism Bitta chiziq chizish](part1_line.uz.html) | 1–4-boblar: regressiya nima, Pirson va Spirmen korrelyatsiyasi, eng kichik kvadratlar, R²·RMSE | AbaBot gʻolib (eng kichik kvadratlar 19 ta : ikki nuqta bogʻlash 27 ta) |
| [2-qism Bir nechta belgi va natijalar jadvali](part2_table.uz.html) | 5–9-boblar: koʻp oʻlchovli regressiya, ŷ = Xβ va soya, natijalar jadvali (koeffitsient·SE·t·p), tuzatilgan R²·AIC, multikollinearlik·PCA | Pashsha gʻolib (AIC tanlash 5,8 ming som : 10 ta belgi 9,6 ming som) |
| [3-qism Qoldiqlar nima deydi](part3_resid.uz.html) | 10–14-boblar: qoldiq grafiklari, dispersiya·normallik·mustaqillik, log·koʻphad, taʼsirchan nuqtalar, Simpson paradoksi | Pashsha gʻolib (ikkinchi darajali egri 8 marta : toʻgʻri chiziq 18 marta) |
| [4-qism Oʻzi topib pastga tushish](part4_learn.uz.html) | 15–20-boblar: gradient tushish, oʻrganish tezligi, SGD, haddan tashqari moslashish, ridge, lasso·elastic net | AbaBot gʻolib (oʻrganish tezligi 0,5 : 0,03) |
| [5-qism Egri modellar va tushuntirish](part5_curve.uz.html) | 21–25-boblar: qaror daraxti, oʻrmon·kuchaytirish, KNN·SVR·neyron tarmoq, Shapley qiymati, SHAP va regressiya koeffitsienti·qoldiq | 주판봇 승 (부스팅 0.42억 : 직선 0.65억) |
| [6-qism Regressiya oilasi](part6_family.uz.html) | 26–30-boblar: logistik, softmax, Puasson, kvantil, panel·koʻp darajali·vaqt qatori | Final: Pashsha gʻolib → **yakuniy 3 : 3** |
| [Amaliyot maydoni](practice/index.uz.html) | Muzqaymoq doʻkoni · Ijara idorasi · Oʻquv fabrikasi · Qabul maslahat xonasi (12 ta vazifa, avtomatik hakamlik) | — |

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilidagi versiyada koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash katagi yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi kirganingizda brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi versiyaga oʻtiladi. Tarjima manzili orqali kirsangiz, shu holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Qanday yasaladi
- Matnlar `data/*.py` (qismlar matni, umumiy belgilar·qisqartmalar·manbalar), `python3 build.py` esa HTML yasaydi.
- Maʼlumot: `python3 tools/gen.py assets/data.js` (doimiy urugʻli oʻquv misoli). Hisob-kitobni brauzer oʻzi bajaradi: `assets/reg.js` (eng kichik kvadratlar, natijalar jadvali, gradient tushish, ridge, lasso, daraxt, kuchaytirish, neyron tarmoq, logistik, Puasson, kvantil, Shapley qiymati).
- Tekshiruv: `python3 tools/verify_numbers.py` (statsmodels·scikit-learn bilan solishtirish), `python3 tools/check.py` (390·1280px, konsol xatolari), `python3 tools/test_practice.py` (amaliyot vazifalari hakamligi).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Bilimlar indeksi va soʻrov manbasi: `kg/` papkasi. Persona tekshiruvi: `docs/PERSONA_REVIEW.md`.

## Manbalar
The Architecture Series «Types of Regression Models», DataInterview «Regression Models»·«Linear Regression», MLTut «Regression Models», @mathemetica «Logistic & Softmax Regression», «Regression Algorithms in Machine Learning», eeanimation «Least-Squares Estimation», «Spearman Rank Correlation», «Multiple Regression Assumption #1 Linearity», Joshua Salami Peter «PCA», Insightforge «OLS», Matt Lee «Bugungi matematik intuitsiya», James va boshqalar (2013) va boshqalar.

Barcha raqamlar bu seriya uchun yaratilgan oʻquv misol maʼlumotlari bilan hisoblangan.

Muallif: Anisulin (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari

---

<a id="ru"></a>

# Конкурс регрессий и анализа — от одной прямой до семейства регрессий

Серия объяснений регрессии для тех, кто впервые встречается с матрицами и векторами. **Команда Дрозофилы** (стажёр Сия · X1 · X2) и **команда АбаБота** (стажёр Моа · ассистент Хару · X3) проводят шесть раундов конкурса регрессий, а **Доктор** судит. Общая мысль всех раундов одна: **сделать ошибку (остатки) как можно меньше и измерять её честно**.

| стр. | Содержание | Итоги раундов |
|---|---|---|
| [Оглавление](index.ru.html) | Две команды, правила конкурса, общая картина, словарь обозначений, исправления по исходным данным | — |
| [Часть 1 Проводим одну линию](part1_line.ru.html) | Главы 1~4: что такое регрессия, корреляции Пирсона и Спирмена, МНК, R² и RMSE | Победил АбаБот (МНК 19 : соединение двух точек 27) |
| [Часть 2 Много признаков и таблица результатов](part2_table.ru.html) | Главы 5~9: множественная регрессия, ŷ = Xβ и тень, таблица результатов (коэффициенты·SE·t·p), скорректированный R²·AIC, мультиколлинеарность·PCA | Победа дрозофилы (выбор по AIC 5,8 тыс. вон : 10 признаков 9,6 тыс. вон) |
| [Часть 3 Что говорят остатки](part3_resid.ru.html) | Главы 10~14: график остатков, гомоскедастичность·нормальность·независимость, логарифм и полиномы, выбросы, парадокс Симпсона | Победила дрозофила (квадратичная кривая 8 раз : прямая 18 раз) |
| [Часть 4 Спускаемся, находя сами](part4_learn.ru.html) | Главы 15~20: спуск по градиенту, скорость обучения, SGD, переобучение, гребень, лассо·эластичная сеть | Победил АбаБот (скорость обучения 0.5 : 0.03) |
| [Часть 5 Кривые модели и объяснения](part5_curve.ru.html) | Главы 21~25: деревья решений, лес·бустинг, KNN·SVR·нейросети, значения Шепли, SHAP против коэффициентов и остатков | 주판봇 승 (부스팅 0.42억 : 직선 0.65억) |
| [Часть 6 Семейство регрессий](part6_family.ru.html) | Главы 26~30: логистическая, софтмакс, пуассон, квантили, панельная·многоуровневая·временной ряд | Финал: победила дрозофила → **итог 3 : 3** |
| [Полигон практики](practice/index.ru.html) | Магазин мороженого · агентство аренды · фабрика обучения · консультация о поступлении (12 миссий, автоматическая проверка) | — |

## Язык

Серия доступна на корейском оригинале и на шести иностранных языках.

- Как выбрать: в верхнем меню выберите язык или нажмите 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы зашли по адресу перевода, страница откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте к адресу `?lang=en` и т. п.
- Файлы языковых версий имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Как собрать
- Тексты лежат в `data/*.py` (по частям, общие персонажи·сокращения·источники), `python3 build.py` создаёт HTML.
- Данные: `python3 tools/gen.py assets/data.js` (учебные примеры с фиксированным зерном). Вычисления выполняет браузер: `assets/reg.js` (МНК·таблица результатов·спуск по градиенту·гребень·лассо·деревья·бустинг·нейросети·логистическая·пуассон·квантили·значения Шепли).
- Проверка: `python3 tools/verify_numbers.py` (сверка со statsmodels·scikit-learn), `python3 tools/check.py` (390·1280px, ошибки консоли), `python3 tools/test_practice.py` (проверка миссий полигона).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Исходники индекса знаний и пакетов запросов: папка `kg/`. Проверка персонажей: `docs/PERSONA_REVIEW.md`.

## Источники
The Architecture Series «Types of Regression Models», DataInterview «Regression Models» и «Linear Regression», MLTut «Regression Models», @mathemetica «Logistic & Softmax Regression», «Regression Algorithms in Machine Learning», eeanimation «Least-Squares Estimation», «Spearman Rank Correlation», «Multiple Regression Assumption #1 Linearity», Joshua Salami Peter «PCA», Insightforge «OLS», Matt Lee «Математическая интуиция дня», James и др. (2013) и другие.

Все числа рассчитаны по учебным данным, созданным специально для этой серии.

Автор — Ан Сансун (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo

---

<a id="vi"></a>

# Giải đấu hồi quy dự đoán·phân tích — Từ một đường thẳng đến cả gia đình hồi quy

Đây là loạt giải thích hồi quy dành cho người mới học ma trận và vectơ. **Đội Ruồi giấm** (thực tập sinh 1 Sia · X1 · X2) và **đội AbaBot** (thực tập sinh 2 Moa · trợ lý Haru · X3) thi đấu sáu vòng hồi quy, còn **Tiến sĩ** làm trọng tài. Ý tưởng xuyên suốt mọi vòng chỉ có một: **làm cho sai lệch (phần dư) nhỏ nhất, và đo đạc một cách trung thực**.

| trang | Nội dung | Kết quả các vòng |
|---|---|---|
| [Mục lục](index.vi.html) | Hai đội, luật thi đấu, bức tranh tổng thể, bảng ký hiệu, và các chỗ đã sửa theo dữ liệu gốc | — |
| [Phần 1 Kẻ một đường thẳng](part1_line.vi.html) | Chương 1~4: Hồi quy là gì, tương quan Pearson·Spearman, bình phương tối thiểu, R²·RMSE | AbaBot thắng (bình phương tối thiểu 19 : nối hai điểm 27) |
| [Phần 2 Nhiều tín hiệu và bảng kết quả](part2_table.vi.html) | Chương 5~9: Hồi quy đa biến, ŷ = Xβ và bóng, bảng kết quả (hệ số·SE·t·p), R² hiệu chỉnh·AIC, đa cộng tuyến·PCA | Fruit Fly wins (AIC selection ₩58,000 : 10 clues ₩96,000) |
| [Phần 3 Phần dư nói gì](part3_resid.vi.html) | Chương 10~14: Biểu đồ phần dư, đồng phương sai·chuẩn·độc lập, log·đa thức, điểm ảnh hưởng, nghịch lý Simpson | Ruồi giấm thắng (đường cong bậc hai 8 lần : đường thẳng 18 lần) |
| [Phần 4 Tự tìm đường xuống dốc](part4_learn.vi.html) | Chương 15~20: Hạ gradient, tốc độ học, SGD, quá khớp, ridge, lasso·elastic net | AbaBot thắng (tốc độ học 0,5 : 0,03) |
| [Phần 5 Mô hình đường cong và giải thích](part5_curve.vi.html) | Chương 21~25: Cây quyết định, rừng·boosting, KNN·SVR·mạng nơ-ron, giá trị Shapley, SHAP so với hệ số hồi quy·phần dư | 주판봇 승 (부스팅 0.42억 : 직선 0.65억) |
| [Phần 6 Gia đình hồi quy](part6_family.vi.html) | Chương 26~30: Logistic, softmax, Poisson, phân vị, bảng·đa tầng·chuỗi thời gian | Chung kết: Ruồi giấm thắng → **chung cuộc 3 : 3** |
| [Phòng thực hành](practice/index.vi.html) | Quán kem · Văn phòng cho thuê · Nhà máy học · Phòng tư vấn đỗ (12 nhiệm vụ, tự chấm điểm) | — |

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: Dùng hộp 🌐 chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trong trình duyệt.
- Tự động chuyển: Khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Cách tạo
- Văn bản nằm trong `data/*.py` (lời thoại theo phần, nhân vật chung, viết tắt, tài liệu tham khảo), và `python3 build.py` tạo ra HTML.
- Dữ liệu tạo bằng `python3 tools/gen.py assets/data.js` (ví dụ giáo dục với hạt giống cố định). Việc tính toán do trình duyệt thực hiện: `assets/reg.js` (bình phương tối thiểu·bảng kết quả·hạ gradient·ridge·lasso·cây·boosting·mạng nơ-ron·logistic·Poisson·phân vị·giá trị Shapley).
- Kiểm tra: `python3 tools/verify_numbers.py` (đối chiếu với statsmodels·scikit-learn), `python3 tools/check.py` (390·1280px, lỗi console), `python3 tools/test_practice.py` (chấm nhiệm vụ phòng thực hành).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Chỉ mục tri thức và bản gốc gói yêu cầu: thư mục `kg/`. Kiểm tra nhân vật: `docs/PERSONA_REVIEW.md`.

## Tài liệu tham khảo
The Architecture Series 「Types of Regression Models」, DataInterview 「Regression Models」·「Linear Regression」, MLTut 「Regression Models」, @mathemetica 「Logistic & Softmax Regression」, 「Regression Algorithms in Machine Learning」, eeanimation 「Least-Squares Estimation」, 「Spearman Rank Correlation」, 「Multiple Regression Assumption #1 Linearity」, Joshua Salami Peter 「PCA」, Insightforge 「OLS」, Matt Lee 「Trực giác toán học hôm nay」, James và cộng sự (2013), v.v.

Mọi con số được tính từ dữ liệu ví dụ giáo dục do chính loạt bài này tạo ra.

Nội dung · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo

---

<a id="zh"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 回归预测·分析大赛 — 从一条直线到回归家族

这是一套为初学矩阵与向量的读者准备的回归解说系列。**果蝇队**（实习生1 西娅 · X1 · X2）与**算盘宝队**（实习生2 茉雅 · 助手 Haru · X3）进行六轮回归比赛，**博士**担任裁判。所有回合共通的想法只有一个：**把误差（残差）降到最小，并诚实地衡量它**。

| 页 | 内容 | 各轮结果 |
|---|---|---|
| [目录](index.zh.html) | 两队、比赛规则、整体概览、符号词典，以及原始资料中已修正之处 | — |
| [第 1 部分 画一条线](part1_line.zh.html) | 第 1~4 章：什么是回归、皮尔逊与斯皮尔曼相关、最小二乘、R²·RMSE | 算盘宝胜（最小二乘 19 个：两点连线 27 个） |
| [第 2 部分 多个线索与结果表](part2_table.zh.html) | 第 5~9 章：多元回归、ŷ = Xβ 与影子、结果表（系数·SE·t·p）、调整 R²·AIC、多重共线性·PCA | 果蝇胜（AIC 选择 5.8 万元：10 个线索 9.6 万元） |
| [第 3 部分 残差在说什么](part3_resid.zh.html) | 第 10~14 章：残差图、等方差·正态性·独立性、对数·多项式、影响点、辛普森悖论 | 果蝇胜（二次曲线 8 次：直线 18 次） |
| [第 4 部分 自己找下坡](part4_learn.zh.html) | 第 15~20 章：梯度下降、学习率、SGD、过拟合、岭回归、Lasso·弹性网 | 算盘宝胜（学习率 0.5：0.03） |
| [第 5 部分 曲线模型与解释](part5_curve.zh.html) | 第 21~25 章：决策树、森林·提升、KNN·SVR·神经网络、Shapley 值、SHAP 对回归系数·残差 | 算盘宝胜（提升 0.42 亿：直线 0.65 亿） |
| [第 6 部分 回归家族](part6_family.zh.html) | 第 26~30 章：逻辑回归、softmax、泊松、分位数、面板·多层·时间序列 | 决赛 果蝇胜 → **最终 3 : 3** |
| [实战练习场](practice/index.zh.html) | 冰淇淋店 · 月租事务所 · 学习工厂 · 录取咨询室（12 项任务，自动判定） | — |

## 语言

本系列可以用韩语原版以及 6 种外语版本阅读。

- 选择方法：点击页面最上方菜单中的 🌐 语言选择框，或右下角的 🌐 横幅即可选择。所选语言会被浏览器记住。
- 自动切换：首次进入韩语页面时，若浏览器语言为受支持的语言，会自动切换到该语言版本。若直接打开译文网址，则会照原样打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 制作方法
- 文案位于 `data/*.py`（各部分文案、共通角色·缩写·参考资料），`python3 build.py` 生成 HTML。
- 数据由 `python3 tools/gen.py assets/data.js` 生成（固定种子的教学示例）。计算由浏览器直接完成：`assets/reg.js`（最小二乘·结果表·梯度下降·岭·Lasso·树·提升·神经网络·逻辑·泊松·分位数·Shapley 值）。
- 检查：`python3 tools/verify_numbers.py`（与 statsmodels·scikit-learn 对照），`python3 tools/check.py`（390·1280px，控制台错误），`python3 tools/test_practice.py`（练习场任务判定）。
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- 知识索引·请求包原始文件：`kg/` 文件夹。人物性格检查：`docs/PERSONA_REVIEW.md`。

## 参考资料
The Architecture Series「Types of Regression Models」，DataInterview「Regression Models」「Linear Regression」，MLTut「Regression Models」，@mathemetica「Logistic & Softmax Regression」，「Regression Algorithms in Machine Learning」，eeanimation「Least-Squares Estimation」「Spearman Rank Correlation」「Multiple Regression Assumption #1 Linearity」，Joshua Salami Peter「PCA」，Insightforge「OLS」，Matt Lee「今日的数学直觉」，James 等 (2013) 等。

所有数字均由为本系列专门制作的教学示例数据计算得出。

文 · 安尚善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo 公司 CEO

---

<a id="en"></a>

# Regression prediction and analysis competition — from one line to the family of regressions

This is a regression explainer series for people learning matrices and vectors for the first time. The **Fruit Fly team** (Intern1 Sia · X1 · X2) and the **AbaBot team** (Intern2 Moa · Assistant Haru · X3) compete in six rounds of regression matches, with the **Doctor** as referee. The one idea running through every round is **make the misses (residuals) as small as possible, and measure them honestly**.

| pages | Content | Round results |
|---|---|---|
| [Contents](index.en.html) | The two teams, match rules, the big picture, a symbol guide, and corrections made to the source material | — |
| [Part 1 Drawing one line](part1_line.en.html) | Chapters 1–4: what regression is, Pearson and Spearman correlation, least squares, R² and RMSE | AbaBot wins (least squares 19 : connect-two-points 27) |
| [Part 2 Many clues and the results table](part2_table.en.html) | Chapters 5–9: multiple regression, ŷ = Xβ and its shadow, the results table (coefficient, SE, t, p), adjusted R² and AIC, multicollinearity and PCA | Fruit Fly wins (AIC selection ₩58,000 : 10 clues ₩96,000) |
| [Part 3 What residuals say](part3_resid.en.html) | Chapters 10–14: residual plots, equal variance, normality, independence, logs and polynomials, influential points, Simpson's paradox | Fruit Fly wins (quadratic curve 8 times : straight line 18 times) |
| [Part 4 Finding the way down by yourself](part4_learn.en.html) | Chapters 15–20: gradient descent, learning rate, SGD, overfitting, ridge, lasso and elastic net | AbaBot wins (learning rate 0.5 : 0.03) |
| [Part 5 Curved models and explanation](part5_curve.en.html) | Chapters 21–25: decision trees, forests and boosting, KNN, SVR and neural networks, Shapley values, SHAP vs regression coefficients and residuals | 算盘宝胜（提升 0.42 亿：直线 0.65 亿） |
| [Part 6 The regression family](part6_family.en.html) | Chapters 26–30: logistic, softmax, Poisson, quantile, panel, multilevel, time series | Final: Fruit Fly wins → **overall 3 : 3** |
| [Practice lab](practice/index.en.html) | Ice cream shop · Rental office · Learning factory · Pass counseling room (12 missions, automatically judged) | — |

## Language

This series is available in the original Korean and six translated editions.

- How to choose: use the 🌐 language selector at the top of the menu, or the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is a supported language, it moves you to that language edition. If you enter through a translated address, it opens as is.
- Add `?lang=en` or similar to the end of the URL to open that language directly.
- Translated files are named in the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | View |
|---|---|---|
| 한국어 | `index.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## How it is built
- The text is in `data/*.py` (per-part text, shared characters, abbreviations, and references). `python3 build.py` generates the HTML.
- Data is generated by `python3 tools/gen.py assets/data.js` (educational examples with a fixed seed). Calculations are done directly in the browser: `assets/reg.js` (least squares, results table, gradient descent, ridge, lasso, trees, boosting, neural networks, logistic, Poisson, quantile, Shapley values).
- Checks: `python3 tools/verify_numbers.py` (compares with statsmodels and scikit-learn), `python3 tools/check.py` (390 and 1280 px, console errors), `python3 tools/test_practice.py` (practice lab mission judging).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Knowledge index and bundle sources: the `kg/` folder. Persona review: `docs/PERSONA_REVIEW.md`.

## References
The Architecture Series "Types of Regression Models", DataInterview "Regression Models" and "Linear Regression", MLTut "Regression Models", @mathemetica "Logistic & Softmax Regression", "Regression Algorithms in Machine Learning", eeanimation "Least-Squares Estimation" and "Spearman Rank Correlation", "Multiple Regression Assumption #1 Linearity", Joshua Salami Peter "PCA", Insightforge "OLS", Matt Lee "Today's Mathematical Intuition", James et al. (2013), and others.

All numbers were calculated from educational example data created for this series.

Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc.

---

<a id="zh"></a>

# 回归预测·分析大赛 — 从一条直线到回归家族

这是一套为初学矩阵与向量的读者准备的回归解说系列。**果蝇队**（实习生1 西娅 · X1 · X2）与**算盘宝队**（实习生2 茉雅 · 助手 Haru · X3）进行六轮回归比赛，**博士**担任裁判。所有回合共通的想法只有一个：**把误差（残差）降到最小，并诚实地衡量它**。

| 页 | 内容 | 各轮结果 |
|---|---|---|
| [目录](index.zh.html) | 两队、比赛规则、整体概览、符号词典，以及原始资料中已修正之处 | — |
| [第 1 部分 画一条线](part1_line.zh.html) | 第 1~4 章：什么是回归、皮尔逊与斯皮尔曼相关、最小二乘、R²·RMSE | 算盘宝胜（最小二乘 19 个：两点连线 27 个） |
| [第 2 部分 多个线索与结果表](part2_table.zh.html) | 第 5~9 章：多元回归、ŷ = Xβ 与影子、结果表（系数·SE·t·p）、调整 R²·AIC、多重共线性·PCA | 果蝇胜（AIC 选择 5.8 万元：10 个线索 9.6 万元） |
| [第 3 部分 残差在说什么](part3_resid.zh.html) | 第 10~14 章：残差图、等方差·正态性·独立性、对数·多项式、影响点、辛普森悖论 | 果蝇胜（二次曲线 8 次：直线 18 次） |
| [第 4 部分 自己找下坡](part4_learn.zh.html) | 第 15~20 章：梯度下降、学习率、SGD、过拟合、岭回归、Lasso·弹性网 | 算盘宝胜（学习率 0.5：0.03） |
| [第 5 部分 曲线模型与解释](part5_curve.zh.html) | 第 21~25 章：决策树、森林·提升、KNN·SVR·神经网络、Shapley 值、SHAP 对回归系数·残差 | 算盘宝胜（提升 0.42 亿：直线 0.65 亿） |
| [第 6 部分 回归家族](part6_family.zh.html) | 第 26~30 章：逻辑回归、softmax、泊松、分位数、面板·多层·时间序列 | 决赛 果蝇胜 → **最终 3 : 3** |
| [实战练习场](practice/index.zh.html) | 冰淇淋店 · 月租事务所 · 学习工厂 · 录取咨询室（12 项任务，自动判定） | — |

## 语言

本系列可以用韩语原版以及 6 种外语版本阅读。

- 选择方法：点击页面最上方菜单中的 🌐 语言选择框，或右下角的 🌐 横幅即可选择。所选语言会被浏览器记住。
- 自动切换：首次进入韩语页面时，若浏览器语言为受支持的语言，会自动切换到该语言版本。若直接打开译文网址，则会照原样打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 制作方法
- 文案位于 `data/*.py`（各部分文案、共通角色·缩写·参考资料），`python3 build.py` 生成 HTML。
- 数据由 `python3 tools/gen.py assets/data.js` 生成（固定种子的教学示例）。计算由浏览器直接完成：`assets/reg.js`（最小二乘·结果表·梯度下降·岭·Lasso·树·提升·神经网络·逻辑·泊松·分位数·Shapley 值）。
- 检查：`python3 tools/verify_numbers.py`（与 statsmodels·scikit-learn 对照），`python3 tools/check.py`（390·1280px，控制台错误），`python3 tools/test_practice.py`（练习场任务判定）。
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- 知识索引·请求包原始文件：`kg/` 文件夹。人物性格检查：`docs/PERSONA_REVIEW.md`。

## 参考资料
The Architecture Series「Types of Regression Models」，DataInterview「Regression Models」「Linear Regression」，MLTut「Regression Models」，@mathemetica「Logistic & Softmax Regression」，「Regression Algorithms in Machine Learning」，eeanimation「Least-Squares Estimation」「Spearman Rank Correlation」「Multiple Regression Assumption #1 Linearity」，Joshua Salami Peter「PCA」，Insightforge「OLS」，Matt Lee「今日的数学直觉」，James 等 (2013) 等。

所有数字均由为本系列专门制作的教学示例数据计算得出。

文 · 安尚善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo 公司 CEO

---

<a id="ja"></a>

# 回帰予測・分析大会 — 一本の直線から回帰の家族まで

行列・ベクトルを初めて学ぶ方のための回帰解説シリーズです。**ショウジョウバエチーム**(インターン1 シア · X1 · X2)と**アバボットチーム**(インターン2 モア · 助手 ハル · X3)が6ラウンドの回帰大会を戦い、**博士**が審判を務めます。すべてのラウンドに共通して流れる考えは一つ、**はずれ(残差)を最も小さく、そして正直に測ること**です。

| ページ | 内容 | ラウンドの結果 |
|---|---|---|
| [目次](index.ja.html) | 二つのチーム、大会のルール、全体像、記号辞典、原データから直したところ | — |
| [パート1 直線を一本引く](part1_line.ja.html) | 第1〜4章: 回帰とは、ピアソン・スピアマンの相関、最小二乗、R²・RMSE | アバボット勝ち (最小二乗19個 : 二点結び27個) |
| [パート2 手がかり複数と結果表](part2_table.ja.html) | 第5〜9章: 重回帰、ŷ = Xβ と影、結果表(係数・SE・t・p)、自由度調整R²・AIC、多重共線性・PCA | ショウジョウバエ勝ち (AIC選択 5.8万円 : 手がかり10個 9.6万円) |
| [パート3 残差が言うこと](part3_resid.ja.html) | 第10〜14章: 残差のグラフ、等分散・正規性・独立、対数・多項式、影響点、シンプソンのパラドックス | ショウジョウバエ勝ち (二次曲線8回 : 直線18回) |
| [パート4 自分で見つけて下る](part4_learn.ja.html) | 第15〜20章: 勾配降下、学習率、SGD、過学習、リッジ、ラッソ・エラスティックネット | アバボット勝ち (学習率0.5 : 0.03) |
| [パート5 曲線モデルと説明](part5_curve.ja.html) | 第21〜25章: 決定木、森・ブースティング、KNN・SVR・ニューラルネット、シャープレイ値、SHAP 対 回帰係数・残差 | アバボット勝ち (ブースティング0.42億 : 直線0.65億) |
| [パート6 回帰の家族](part6_family.ja.html) | 第26〜30章: ロジスティック、ソフトマックス、ポアソン、分位点、パネル・多層・時系列 | 決勝 ショウジョウバエ勝ち → **最終 3 : 3** |
| [実戦演習場](practice/index.ja.html) | アイスクリーム店 · 家賃事務所 · 学習工場 · 合格相談室 (課題12個、自動判定) | — |

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版へ移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 作り方
- 文言は `data/*.py`(パートごとの文言、共通のキャラクター・略語・参考資料)に書き、`python3 build.py` がHTMLを作ります。
- データは `python3 tools/gen.py assets/data.js`(固定の種による教育用の例)。計算はブラウザが直接行います: `assets/reg.js`(最小二乗・結果表・勾配降下・リッジ・ラッソ・木・ブースティング・ニューラルネット・ロジスティック・ポアソン・分位点・シャープレイ値)。
- 点検: `python3 tools/verify_numbers.py`(statsmodels・scikit-learnと照合)、`python3 tools/check.py`(390・1280px、コンソールエラー)、`python3 tools/test_practice.py`(演習場の課題判定)。
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- 知識索引・依頼の束の原本: `kg/` フォルダ。ペルソナ検査: `docs/PERSONA_REVIEW.md`。

## 参考資料
The Architecture Series 「Types of Regression Models」、DataInterview 「Regression Models」・「Linear Regression」、MLTut 「Regression Models」、@mathemetica 「Logistic & Softmax Regression」、「Regression Algorithms in Machine Learning」、eeanimation 「Least-Squares Estimation」、「Spearman Rank Correlation」、「Multiple Regression Assumption #1 Linearity」、Joshua Salami Peter 「PCA」、Insightforge 「OLS」、Matt Lee 「今日の数学的直観」、James ら (2013) など。

数字はすべてこのシリーズのために作った教育用の例データで計算しました。

文 · 安相善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (株)M-Robo 代表

---

<a id="uz"></a>

# Regressiya bashorat va tahlil musobaqasi — bitta toʻgʻri chiziqdan regressiya oilasigacha

Matritsa va vektorlarni yangi oʻrganayotganlar uchun regressiya izohlar seriyasi. **Pashsha jamoasi** (stajyor 1 Sia · X1 · X2) va **AbaBot jamoasi** (stajyor 2 Moa · yordamchi Haru · X3) oltita raundli regressiya musobaqasida bellashadi, **doktor** hakam. Barcha raundlarda bir xil gʻoya: **xatoni (qoldiqni) eng kichik qilish va uni halol oʻlchash**.

| bet | Mazmun | Raund natijalari |
|---|---|---|
| [Mundarija](index.uz.html) | Ikki jamoa, musobaqa qoidalari, umumiy manzara, belgilar lugʻati, asl maʼlumotda tuzatilgan joylar | — |
| [1-qism Bitta chiziq chizish](part1_line.uz.html) | 1–4-boblar: regressiya nima, Pirson va Spirmen korrelyatsiyasi, eng kichik kvadratlar, R²·RMSE | AbaBot gʻolib (eng kichik kvadratlar 19 ta : ikki nuqta bogʻlash 27 ta) |
| [2-qism Bir nechta belgi va natijalar jadvali](part2_table.uz.html) | 5–9-boblar: koʻp oʻlchovli regressiya, ŷ = Xβ va soya, natijalar jadvali (koeffitsient·SE·t·p), tuzatilgan R²·AIC, multikollinearlik·PCA | Pashsha gʻolib (AIC tanlash 5,8 ming som : 10 ta belgi 9,6 ming som) |
| [3-qism Qoldiqlar nima deydi](part3_resid.uz.html) | 10–14-boblar: qoldiq grafiklari, dispersiya·normallik·mustaqillik, log·koʻphad, taʼsirchan nuqtalar, Simpson paradoksi | Pashsha gʻolib (ikkinchi darajali egri 8 marta : toʻgʻri chiziq 18 marta) |
| [4-qism Oʻzi topib pastga tushish](part4_learn.uz.html) | 15–20-boblar: gradient tushish, oʻrganish tezligi, SGD, haddan tashqari moslashish, ridge, lasso·elastic net | AbaBot gʻolib (oʻrganish tezligi 0,5 : 0,03) |
| [5-qism Egri modellar va tushuntirish](part5_curve.uz.html) | 21–25-boblar: qaror daraxti, oʻrmon·kuchaytirish, KNN·SVR·neyron tarmoq, Shapley qiymati, SHAP va regressiya koeffitsienti·qoldiq | 算盘宝胜（提升 0.42 亿：直线 0.65 亿） |
| [6-qism Regressiya oilasi](part6_family.uz.html) | 26–30-boblar: logistik, softmax, Puasson, kvantil, panel·koʻp darajali·vaqt qatori | Final: Pashsha gʻolib → **yakuniy 3 : 3** |
| [Amaliyot maydoni](practice/index.uz.html) | Muzqaymoq doʻkoni · Ijara idorasi · Oʻquv fabrikasi · Qabul maslahat xonasi (12 ta vazifa, avtomatik hakamlik) | — |

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilidagi versiyada koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash katagi yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi kirganingizda brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi versiyaga oʻtiladi. Tarjima manzili orqali kirsangiz, shu holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Qanday yasaladi
- Matnlar `data/*.py` (qismlar matni, umumiy belgilar·qisqartmalar·manbalar), `python3 build.py` esa HTML yasaydi.
- Maʼlumot: `python3 tools/gen.py assets/data.js` (doimiy urugʻli oʻquv misoli). Hisob-kitobni brauzer oʻzi bajaradi: `assets/reg.js` (eng kichik kvadratlar, natijalar jadvali, gradient tushish, ridge, lasso, daraxt, kuchaytirish, neyron tarmoq, logistik, Puasson, kvantil, Shapley qiymati).
- Tekshiruv: `python3 tools/verify_numbers.py` (statsmodels·scikit-learn bilan solishtirish), `python3 tools/check.py` (390·1280px, konsol xatolari), `python3 tools/test_practice.py` (amaliyot vazifalari hakamligi).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Bilimlar indeksi va soʻrov manbasi: `kg/` papkasi. Persona tekshiruvi: `docs/PERSONA_REVIEW.md`.

## Manbalar
The Architecture Series «Types of Regression Models», DataInterview «Regression Models»·«Linear Regression», MLTut «Regression Models», @mathemetica «Logistic & Softmax Regression», «Regression Algorithms in Machine Learning», eeanimation «Least-Squares Estimation», «Spearman Rank Correlation», «Multiple Regression Assumption #1 Linearity», Joshua Salami Peter «PCA», Insightforge «OLS», Matt Lee «Bugungi matematik intuitsiya», James va boshqalar (2013) va boshqalar.

Barcha raqamlar bu seriya uchun yaratilgan oʻquv misol maʼlumotlari bilan hisoblangan.

Muallif: Anisulin (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari

---

<a id="ru"></a>

# Конкурс регрессий и анализа — от одной прямой до семейства регрессий

Серия объяснений регрессии для тех, кто впервые встречается с матрицами и векторами. **Команда Дрозофилы** (стажёр Сия · X1 · X2) и **команда АбаБота** (стажёр Моа · ассистент Хару · X3) проводят шесть раундов конкурса регрессий, а **Доктор** судит. Общая мысль всех раундов одна: **сделать ошибку (остатки) как можно меньше и измерять её честно**.

| стр. | Содержание | Итоги раундов |
|---|---|---|
| [Оглавление](index.ru.html) | Две команды, правила конкурса, общая картина, словарь обозначений, исправления по исходным данным | — |
| [Часть 1 Проводим одну линию](part1_line.ru.html) | Главы 1~4: что такое регрессия, корреляции Пирсона и Спирмена, МНК, R² и RMSE | Победил АбаБот (МНК 19 : соединение двух точек 27) |
| [Часть 2 Много признаков и таблица результатов](part2_table.ru.html) | Главы 5~9: множественная регрессия, ŷ = Xβ и тень, таблица результатов (коэффициенты·SE·t·p), скорректированный R²·AIC, мультиколлинеарность·PCA | Победа дрозофилы (выбор по AIC 5,8 тыс. вон : 10 признаков 9,6 тыс. вон) |
| [Часть 3 Что говорят остатки](part3_resid.ru.html) | Главы 10~14: график остатков, гомоскедастичность·нормальность·независимость, логарифм и полиномы, выбросы, парадокс Симпсона | Победила дрозофила (квадратичная кривая 8 раз : прямая 18 раз) |
| [Часть 4 Спускаемся, находя сами](part4_learn.ru.html) | Главы 15~20: спуск по градиенту, скорость обучения, SGD, переобучение, гребень, лассо·эластичная сеть | Победил АбаБот (скорость обучения 0.5 : 0.03) |
| [Часть 5 Кривые модели и объяснения](part5_curve.ru.html) | Главы 21~25: деревья решений, лес·бустинг, KNN·SVR·нейросети, значения Шепли, SHAP против коэффициентов и остатков | 算盘宝胜（提升 0.42 亿：直线 0.65 亿） |
| [Часть 6 Семейство регрессий](part6_family.ru.html) | Главы 26~30: логистическая, софтмакс, пуассон, квантили, панельная·многоуровневая·временной ряд | Финал: победила дрозофила → **итог 3 : 3** |
| [Полигон практики](practice/index.ru.html) | Магазин мороженого · агентство аренды · фабрика обучения · консультация о поступлении (12 миссий, автоматическая проверка) | — |

## Язык

Серия доступна на корейском оригинале и на шести иностранных языках.

- Как выбрать: в верхнем меню выберите язык или нажмите 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы зашли по адресу перевода, страница откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте к адресу `?lang=en` и т. п.
- Файлы языковых версий имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Как собрать
- Тексты лежат в `data/*.py` (по частям, общие персонажи·сокращения·источники), `python3 build.py` создаёт HTML.
- Данные: `python3 tools/gen.py assets/data.js` (учебные примеры с фиксированным зерном). Вычисления выполняет браузер: `assets/reg.js` (МНК·таблица результатов·спуск по градиенту·гребень·лассо·деревья·бустинг·нейросети·логистическая·пуассон·квантили·значения Шепли).
- Проверка: `python3 tools/verify_numbers.py` (сверка со statsmodels·scikit-learn), `python3 tools/check.py` (390·1280px, ошибки консоли), `python3 tools/test_practice.py` (проверка миссий полигона).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Исходники индекса знаний и пакетов запросов: папка `kg/`. Проверка персонажей: `docs/PERSONA_REVIEW.md`.

## Источники
The Architecture Series «Types of Regression Models», DataInterview «Regression Models» и «Linear Regression», MLTut «Regression Models», @mathemetica «Logistic & Softmax Regression», «Regression Algorithms in Machine Learning», eeanimation «Least-Squares Estimation», «Spearman Rank Correlation», «Multiple Regression Assumption #1 Linearity», Joshua Salami Peter «PCA», Insightforge «OLS», Matt Lee «Математическая интуиция дня», James и др. (2013) и другие.

Все числа рассчитаны по учебным данным, созданным специально для этой серии.

Автор — Ан Сансун (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo

---

<a id="vi"></a>

# Giải đấu hồi quy dự đoán·phân tích — Từ một đường thẳng đến cả gia đình hồi quy

Đây là loạt giải thích hồi quy dành cho người mới học ma trận và vectơ. **Đội Ruồi giấm** (thực tập sinh 1 Sia · X1 · X2) và **đội AbaBot** (thực tập sinh 2 Moa · trợ lý Haru · X3) thi đấu sáu vòng hồi quy, còn **Tiến sĩ** làm trọng tài. Ý tưởng xuyên suốt mọi vòng chỉ có một: **làm cho sai lệch (phần dư) nhỏ nhất, và đo đạc một cách trung thực**.

| trang | Nội dung | Kết quả các vòng |
|---|---|---|
| [Mục lục](index.vi.html) | Hai đội, luật thi đấu, bức tranh tổng thể, bảng ký hiệu, và các chỗ đã sửa theo dữ liệu gốc | — |
| [Phần 1 Kẻ một đường thẳng](part1_line.vi.html) | Chương 1~4: Hồi quy là gì, tương quan Pearson·Spearman, bình phương tối thiểu, R²·RMSE | AbaBot thắng (bình phương tối thiểu 19 : nối hai điểm 27) |
| [Phần 2 Nhiều tín hiệu và bảng kết quả](part2_table.vi.html) | Chương 5~9: Hồi quy đa biến, ŷ = Xβ và bóng, bảng kết quả (hệ số·SE·t·p), R² hiệu chỉnh·AIC, đa cộng tuyến·PCA | 果蝇胜（AIC 选择 5.8 万元：10 个线索 9.6 万元） |
| [Phần 3 Phần dư nói gì](part3_resid.vi.html) | Chương 10~14: Biểu đồ phần dư, đồng phương sai·chuẩn·độc lập, log·đa thức, điểm ảnh hưởng, nghịch lý Simpson | Ruồi giấm thắng (đường cong bậc hai 8 lần : đường thẳng 18 lần) |
| [Phần 4 Tự tìm đường xuống dốc](part4_learn.vi.html) | Chương 15~20: Hạ gradient, tốc độ học, SGD, quá khớp, ridge, lasso·elastic net | AbaBot thắng (tốc độ học 0,5 : 0,03) |
| [Phần 5 Mô hình đường cong và giải thích](part5_curve.vi.html) | Chương 21~25: Cây quyết định, rừng·boosting, KNN·SVR·mạng nơ-ron, giá trị Shapley, SHAP so với hệ số hồi quy·phần dư | 算盘宝胜（提升 0.42 亿：直线 0.65 亿） |
| [Phần 6 Gia đình hồi quy](part6_family.vi.html) | Chương 26~30: Logistic, softmax, Poisson, phân vị, bảng·đa tầng·chuỗi thời gian | Chung kết: Ruồi giấm thắng → **chung cuộc 3 : 3** |
| [Phòng thực hành](practice/index.vi.html) | Quán kem · Văn phòng cho thuê · Nhà máy học · Phòng tư vấn đỗ (12 nhiệm vụ, tự chấm điểm) | — |

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: Dùng hộp 🌐 chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trong trình duyệt.
- Tự động chuyển: Khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Cách tạo
- Văn bản nằm trong `data/*.py` (lời thoại theo phần, nhân vật chung, viết tắt, tài liệu tham khảo), và `python3 build.py` tạo ra HTML.
- Dữ liệu tạo bằng `python3 tools/gen.py assets/data.js` (ví dụ giáo dục với hạt giống cố định). Việc tính toán do trình duyệt thực hiện: `assets/reg.js` (bình phương tối thiểu·bảng kết quả·hạ gradient·ridge·lasso·cây·boosting·mạng nơ-ron·logistic·Poisson·phân vị·giá trị Shapley).
- Kiểm tra: `python3 tools/verify_numbers.py` (đối chiếu với statsmodels·scikit-learn), `python3 tools/check.py` (390·1280px, lỗi console), `python3 tools/test_practice.py` (chấm nhiệm vụ phòng thực hành).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Chỉ mục tri thức và bản gốc gói yêu cầu: thư mục `kg/`. Kiểm tra nhân vật: `docs/PERSONA_REVIEW.md`.

## Tài liệu tham khảo
The Architecture Series 「Types of Regression Models」, DataInterview 「Regression Models」·「Linear Regression」, MLTut 「Regression Models」, @mathemetica 「Logistic & Softmax Regression」, 「Regression Algorithms in Machine Learning」, eeanimation 「Least-Squares Estimation」, 「Spearman Rank Correlation」, 「Multiple Regression Assumption #1 Linearity」, Joshua Salami Peter 「PCA」, Insightforge 「OLS」, Matt Lee 「Trực giác toán học hôm nay」, James và cộng sự (2013), v.v.

Mọi con số được tính từ dữ liệu ví dụ giáo dục do chính loạt bài này tạo ra.

Nội dung · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo

---

<a id="ja"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 回帰予測・分析大会 — 一本の直線から回帰の家族まで

行列・ベクトルを初めて学ぶ方のための回帰解説シリーズです。**ショウジョウバエチーム**(インターン1 シア · X1 · X2)と**アバボットチーム**(インターン2 モア · 助手 ハル · X3)が6ラウンドの回帰大会を戦い、**博士**が審判を務めます。すべてのラウンドに共通して流れる考えは一つ、**はずれ(残差)を最も小さく、そして正直に測ること**です。

| ページ | 内容 | ラウンドの結果 |
|---|---|---|
| [目次](index.ja.html) | 二つのチーム、大会のルール、全体像、記号辞典、原データから直したところ | — |
| [パート1 直線を一本引く](part1_line.ja.html) | 第1〜4章: 回帰とは、ピアソン・スピアマンの相関、最小二乗、R²・RMSE | アバボット勝ち (最小二乗19個 : 二点結び27個) |
| [パート2 手がかり複数と結果表](part2_table.ja.html) | 第5〜9章: 重回帰、ŷ = Xβ と影、結果表(係数・SE・t・p)、自由度調整R²・AIC、多重共線性・PCA | ショウジョウバエ勝ち (AIC選択 5.8万円 : 手がかり10個 9.6万円) |
| [パート3 残差が言うこと](part3_resid.ja.html) | 第10〜14章: 残差のグラフ、等分散・正規性・独立、対数・多項式、影響点、シンプソンのパラドックス | ショウジョウバエ勝ち (二次曲線8回 : 直線18回) |
| [パート4 自分で見つけて下る](part4_learn.ja.html) | 第15〜20章: 勾配降下、学習率、SGD、過学習、リッジ、ラッソ・エラスティックネット | アバボット勝ち (学習率0.5 : 0.03) |
| [パート5 曲線モデルと説明](part5_curve.ja.html) | 第21〜25章: 決定木、森・ブースティング、KNN・SVR・ニューラルネット、シャープレイ値、SHAP 対 回帰係数・残差 | アバボット勝ち (ブースティング0.42億 : 直線0.65億) |
| [パート6 回帰の家族](part6_family.ja.html) | 第26〜30章: ロジスティック、ソフトマックス、ポアソン、分位点、パネル・多層・時系列 | 決勝 ショウジョウバエ勝ち → **最終 3 : 3** |
| [実戦演習場](practice/index.ja.html) | アイスクリーム店 · 家賃事務所 · 学習工場 · 合格相談室 (課題12個、自動判定) | — |

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版へ移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 作り方
- 文言は `data/*.py`(パートごとの文言、共通のキャラクター・略語・参考資料)に書き、`python3 build.py` がHTMLを作ります。
- データは `python3 tools/gen.py assets/data.js`(固定の種による教育用の例)。計算はブラウザが直接行います: `assets/reg.js`(最小二乗・結果表・勾配降下・リッジ・ラッソ・木・ブースティング・ニューラルネット・ロジスティック・ポアソン・分位点・シャープレイ値)。
- 点検: `python3 tools/verify_numbers.py`(statsmodels・scikit-learnと照合)、`python3 tools/check.py`(390・1280px、コンソールエラー)、`python3 tools/test_practice.py`(演習場の課題判定)。
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- 知識索引・依頼の束の原本: `kg/` フォルダ。ペルソナ検査: `docs/PERSONA_REVIEW.md`。

## 参考資料
The Architecture Series 「Types of Regression Models」、DataInterview 「Regression Models」・「Linear Regression」、MLTut 「Regression Models」、@mathemetica 「Logistic & Softmax Regression」、「Regression Algorithms in Machine Learning」、eeanimation 「Least-Squares Estimation」、「Spearman Rank Correlation」、「Multiple Regression Assumption #1 Linearity」、Joshua Salami Peter 「PCA」、Insightforge 「OLS」、Matt Lee 「今日の数学的直観」、James ら (2013) など。

数字はすべてこのシリーズのために作った教育用の例データで計算しました。

文 · 安相善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (株)M-Robo 代表

---

<a id="en"></a>

# Regression prediction and analysis competition — from one line to the family of regressions

This is a regression explainer series for people learning matrices and vectors for the first time. The **Fruit Fly team** (Intern1 Sia · X1 · X2) and the **AbaBot team** (Intern2 Moa · Assistant Haru · X3) compete in six rounds of regression matches, with the **Doctor** as referee. The one idea running through every round is **make the misses (residuals) as small as possible, and measure them honestly**.

| pages | Content | Round results |
|---|---|---|
| [Contents](index.en.html) | The two teams, match rules, the big picture, a symbol guide, and corrections made to the source material | — |
| [Part 1 Drawing one line](part1_line.en.html) | Chapters 1–4: what regression is, Pearson and Spearman correlation, least squares, R² and RMSE | AbaBot wins (least squares 19 : connect-two-points 27) |
| [Part 2 Many clues and the results table](part2_table.en.html) | Chapters 5–9: multiple regression, ŷ = Xβ and its shadow, the results table (coefficient, SE, t, p), adjusted R² and AIC, multicollinearity and PCA | Fruit Fly wins (AIC selection ₩58,000 : 10 clues ₩96,000) |
| [Part 3 What residuals say](part3_resid.en.html) | Chapters 10–14: residual plots, equal variance, normality, independence, logs and polynomials, influential points, Simpson's paradox | Fruit Fly wins (quadratic curve 8 times : straight line 18 times) |
| [Part 4 Finding the way down by yourself](part4_learn.en.html) | Chapters 15–20: gradient descent, learning rate, SGD, overfitting, ridge, lasso and elastic net | AbaBot wins (learning rate 0.5 : 0.03) |
| [Part 5 Curved models and explanation](part5_curve.en.html) | Chapters 21–25: decision trees, forests and boosting, KNN, SVR and neural networks, Shapley values, SHAP vs regression coefficients and residuals | アバボット勝ち (ブースティング0.42億 : 直線0.65億) |
| [Part 6 The regression family](part6_family.en.html) | Chapters 26–30: logistic, softmax, Poisson, quantile, panel, multilevel, time series | Final: Fruit Fly wins → **overall 3 : 3** |
| [Practice lab](practice/index.en.html) | Ice cream shop · Rental office · Learning factory · Pass counseling room (12 missions, automatically judged) | — |

## Language

This series is available in the original Korean and six translated editions.

- How to choose: use the 🌐 language selector at the top of the menu, or the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is a supported language, it moves you to that language edition. If you enter through a translated address, it opens as is.
- Add `?lang=en` or similar to the end of the URL to open that language directly.
- Translated files are named in the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | View |
|---|---|---|
| 한국어 | `index.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## How it is built
- The text is in `data/*.py` (per-part text, shared characters, abbreviations, and references). `python3 build.py` generates the HTML.
- Data is generated by `python3 tools/gen.py assets/data.js` (educational examples with a fixed seed). Calculations are done directly in the browser: `assets/reg.js` (least squares, results table, gradient descent, ridge, lasso, trees, boosting, neural networks, logistic, Poisson, quantile, Shapley values).
- Checks: `python3 tools/verify_numbers.py` (compares with statsmodels and scikit-learn), `python3 tools/check.py` (390 and 1280 px, console errors), `python3 tools/test_practice.py` (practice lab mission judging).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Knowledge index and bundle sources: the `kg/` folder. Persona review: `docs/PERSONA_REVIEW.md`.

## References
The Architecture Series "Types of Regression Models", DataInterview "Regression Models" and "Linear Regression", MLTut "Regression Models", @mathemetica "Logistic & Softmax Regression", "Regression Algorithms in Machine Learning", eeanimation "Least-Squares Estimation" and "Spearman Rank Correlation", "Multiple Regression Assumption #1 Linearity", Joshua Salami Peter "PCA", Insightforge "OLS", Matt Lee "Today's Mathematical Intuition", James et al. (2013), and others.

All numbers were calculated from educational example data created for this series.

Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc.

---

<a id="zh"></a>

# 回归预测·分析大赛 — 从一条直线到回归家族

这是一套为初学矩阵与向量的读者准备的回归解说系列。**果蝇队**（实习生1 西娅 · X1 · X2）与**算盘宝队**（实习生2 茉雅 · 助手 Haru · X3）进行六轮回归比赛，**博士**担任裁判。所有回合共通的想法只有一个：**把误差（残差）降到最小，并诚实地衡量它**。

| 页 | 内容 | 各轮结果 |
|---|---|---|
| [目录](index.zh.html) | 两队、比赛规则、整体概览、符号词典，以及原始资料中已修正之处 | — |
| [第 1 部分 画一条线](part1_line.zh.html) | 第 1~4 章：什么是回归、皮尔逊与斯皮尔曼相关、最小二乘、R²·RMSE | 算盘宝胜（最小二乘 19 个：两点连线 27 个） |
| [第 2 部分 多个线索与结果表](part2_table.zh.html) | 第 5~9 章：多元回归、ŷ = Xβ 与影子、结果表（系数·SE·t·p）、调整 R²·AIC、多重共线性·PCA | 果蝇胜（AIC 选择 5.8 万元：10 个线索 9.6 万元） |
| [第 3 部分 残差在说什么](part3_resid.zh.html) | 第 10~14 章：残差图、等方差·正态性·独立性、对数·多项式、影响点、辛普森悖论 | 果蝇胜（二次曲线 8 次：直线 18 次） |
| [第 4 部分 自己找下坡](part4_learn.zh.html) | 第 15~20 章：梯度下降、学习率、SGD、过拟合、岭回归、Lasso·弹性网 | 算盘宝胜（学习率 0.5：0.03） |
| [第 5 部分 曲线模型与解释](part5_curve.zh.html) | 第 21~25 章：决策树、森林·提升、KNN·SVR·神经网络、Shapley 值、SHAP 对回归系数·残差 | 算盘宝胜（提升 0.42 亿：直线 0.65 亿） |
| [第 6 部分 回归家族](part6_family.zh.html) | 第 26~30 章：逻辑回归、softmax、泊松、分位数、面板·多层·时间序列 | 决赛 果蝇胜 → **最终 3 : 3** |
| [实战练习场](practice/index.zh.html) | 冰淇淋店 · 月租事务所 · 学习工厂 · 录取咨询室（12 项任务，自动判定） | — |

## 语言

本系列可以用韩语原版以及 6 种外语版本阅读。

- 选择方法：点击页面最上方菜单中的 🌐 语言选择框，或右下角的 🌐 横幅即可选择。所选语言会被浏览器记住。
- 自动切换：首次进入韩语页面时，若浏览器语言为受支持的语言，会自动切换到该语言版本。若直接打开译文网址，则会照原样打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 制作方法
- 文案位于 `data/*.py`（各部分文案、共通角色·缩写·参考资料），`python3 build.py` 生成 HTML。
- 数据由 `python3 tools/gen.py assets/data.js` 生成（固定种子的教学示例）。计算由浏览器直接完成：`assets/reg.js`（最小二乘·结果表·梯度下降·岭·Lasso·树·提升·神经网络·逻辑·泊松·分位数·Shapley 值）。
- 检查：`python3 tools/verify_numbers.py`（与 statsmodels·scikit-learn 对照），`python3 tools/check.py`（390·1280px，控制台错误），`python3 tools/test_practice.py`（练习场任务判定）。
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- 知识索引·请求包原始文件：`kg/` 文件夹。人物性格检查：`docs/PERSONA_REVIEW.md`。

## 参考资料
The Architecture Series「Types of Regression Models」，DataInterview「Regression Models」「Linear Regression」，MLTut「Regression Models」，@mathemetica「Logistic & Softmax Regression」，「Regression Algorithms in Machine Learning」，eeanimation「Least-Squares Estimation」「Spearman Rank Correlation」「Multiple Regression Assumption #1 Linearity」，Joshua Salami Peter「PCA」，Insightforge「OLS」，Matt Lee「今日的数学直觉」，James 等 (2013) 等。

所有数字均由为本系列专门制作的教学示例数据计算得出。

文 · 安尚善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo 公司 CEO

---

<a id="ja"></a>

# 回帰予測・分析大会 — 一本の直線から回帰の家族まで

行列・ベクトルを初めて学ぶ方のための回帰解説シリーズです。**ショウジョウバエチーム**(インターン1 シア · X1 · X2)と**アバボットチーム**(インターン2 モア · 助手 ハル · X3)が6ラウンドの回帰大会を戦い、**博士**が審判を務めます。すべてのラウンドに共通して流れる考えは一つ、**はずれ(残差)を最も小さく、そして正直に測ること**です。

| ページ | 内容 | ラウンドの結果 |
|---|---|---|
| [目次](index.ja.html) | 二つのチーム、大会のルール、全体像、記号辞典、原データから直したところ | — |
| [パート1 直線を一本引く](part1_line.ja.html) | 第1〜4章: 回帰とは、ピアソン・スピアマンの相関、最小二乗、R²・RMSE | アバボット勝ち (最小二乗19個 : 二点結び27個) |
| [パート2 手がかり複数と結果表](part2_table.ja.html) | 第5〜9章: 重回帰、ŷ = Xβ と影、結果表(係数・SE・t・p)、自由度調整R²・AIC、多重共線性・PCA | ショウジョウバエ勝ち (AIC選択 5.8万円 : 手がかり10個 9.6万円) |
| [パート3 残差が言うこと](part3_resid.ja.html) | 第10〜14章: 残差のグラフ、等分散・正規性・独立、対数・多項式、影響点、シンプソンのパラドックス | ショウジョウバエ勝ち (二次曲線8回 : 直線18回) |
| [パート4 自分で見つけて下る](part4_learn.ja.html) | 第15〜20章: 勾配降下、学習率、SGD、過学習、リッジ、ラッソ・エラスティックネット | アバボット勝ち (学習率0.5 : 0.03) |
| [パート5 曲線モデルと説明](part5_curve.ja.html) | 第21〜25章: 決定木、森・ブースティング、KNN・SVR・ニューラルネット、シャープレイ値、SHAP 対 回帰係数・残差 | アバボット勝ち (ブースティング0.42億 : 直線0.65億) |
| [パート6 回帰の家族](part6_family.ja.html) | 第26〜30章: ロジスティック、ソフトマックス、ポアソン、分位点、パネル・多層・時系列 | 決勝 ショウジョウバエ勝ち → **最終 3 : 3** |
| [実戦演習場](practice/index.ja.html) | アイスクリーム店 · 家賃事務所 · 学習工場 · 合格相談室 (課題12個、自動判定) | — |

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版へ移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 作り方
- 文言は `data/*.py`(パートごとの文言、共通のキャラクター・略語・参考資料)に書き、`python3 build.py` がHTMLを作ります。
- データは `python3 tools/gen.py assets/data.js`(固定の種による教育用の例)。計算はブラウザが直接行います: `assets/reg.js`(最小二乗・結果表・勾配降下・リッジ・ラッソ・木・ブースティング・ニューラルネット・ロジスティック・ポアソン・分位点・シャープレイ値)。
- 点検: `python3 tools/verify_numbers.py`(statsmodels・scikit-learnと照合)、`python3 tools/check.py`(390・1280px、コンソールエラー)、`python3 tools/test_practice.py`(演習場の課題判定)。
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- 知識索引・依頼の束の原本: `kg/` フォルダ。ペルソナ検査: `docs/PERSONA_REVIEW.md`。

## 参考資料
The Architecture Series 「Types of Regression Models」、DataInterview 「Regression Models」・「Linear Regression」、MLTut 「Regression Models」、@mathemetica 「Logistic & Softmax Regression」、「Regression Algorithms in Machine Learning」、eeanimation 「Least-Squares Estimation」、「Spearman Rank Correlation」、「Multiple Regression Assumption #1 Linearity」、Joshua Salami Peter 「PCA」、Insightforge 「OLS」、Matt Lee 「今日の数学的直観」、James ら (2013) など。

数字はすべてこのシリーズのために作った教育用の例データで計算しました。

文 · 安相善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (株)M-Robo 代表

---

<a id="uz"></a>

# Regressiya bashorat va tahlil musobaqasi — bitta toʻgʻri chiziqdan regressiya oilasigacha

Matritsa va vektorlarni yangi oʻrganayotganlar uchun regressiya izohlar seriyasi. **Pashsha jamoasi** (stajyor 1 Sia · X1 · X2) va **AbaBot jamoasi** (stajyor 2 Moa · yordamchi Haru · X3) oltita raundli regressiya musobaqasida bellashadi, **doktor** hakam. Barcha raundlarda bir xil gʻoya: **xatoni (qoldiqni) eng kichik qilish va uni halol oʻlchash**.

| bet | Mazmun | Raund natijalari |
|---|---|---|
| [Mundarija](index.uz.html) | Ikki jamoa, musobaqa qoidalari, umumiy manzara, belgilar lugʻati, asl maʼlumotda tuzatilgan joylar | — |
| [1-qism Bitta chiziq chizish](part1_line.uz.html) | 1–4-boblar: regressiya nima, Pirson va Spirmen korrelyatsiyasi, eng kichik kvadratlar, R²·RMSE | AbaBot gʻolib (eng kichik kvadratlar 19 ta : ikki nuqta bogʻlash 27 ta) |
| [2-qism Bir nechta belgi va natijalar jadvali](part2_table.uz.html) | 5–9-boblar: koʻp oʻlchovli regressiya, ŷ = Xβ va soya, natijalar jadvali (koeffitsient·SE·t·p), tuzatilgan R²·AIC, multikollinearlik·PCA | Pashsha gʻolib (AIC tanlash 5,8 ming som : 10 ta belgi 9,6 ming som) |
| [3-qism Qoldiqlar nima deydi](part3_resid.uz.html) | 10–14-boblar: qoldiq grafiklari, dispersiya·normallik·mustaqillik, log·koʻphad, taʼsirchan nuqtalar, Simpson paradoksi | Pashsha gʻolib (ikkinchi darajali egri 8 marta : toʻgʻri chiziq 18 marta) |
| [4-qism Oʻzi topib pastga tushish](part4_learn.uz.html) | 15–20-boblar: gradient tushish, oʻrganish tezligi, SGD, haddan tashqari moslashish, ridge, lasso·elastic net | AbaBot gʻolib (oʻrganish tezligi 0,5 : 0,03) |
| [5-qism Egri modellar va tushuntirish](part5_curve.uz.html) | 21–25-boblar: qaror daraxti, oʻrmon·kuchaytirish, KNN·SVR·neyron tarmoq, Shapley qiymati, SHAP va regressiya koeffitsienti·qoldiq | アバボット勝ち (ブースティング0.42億 : 直線0.65億) |
| [6-qism Regressiya oilasi](part6_family.uz.html) | 26–30-boblar: logistik, softmax, Puasson, kvantil, panel·koʻp darajali·vaqt qatori | Final: Pashsha gʻolib → **yakuniy 3 : 3** |
| [Amaliyot maydoni](practice/index.uz.html) | Muzqaymoq doʻkoni · Ijara idorasi · Oʻquv fabrikasi · Qabul maslahat xonasi (12 ta vazifa, avtomatik hakamlik) | — |

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilidagi versiyada koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash katagi yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi kirganingizda brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi versiyaga oʻtiladi. Tarjima manzili orqali kirsangiz, shu holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Qanday yasaladi
- Matnlar `data/*.py` (qismlar matni, umumiy belgilar·qisqartmalar·manbalar), `python3 build.py` esa HTML yasaydi.
- Maʼlumot: `python3 tools/gen.py assets/data.js` (doimiy urugʻli oʻquv misoli). Hisob-kitobni brauzer oʻzi bajaradi: `assets/reg.js` (eng kichik kvadratlar, natijalar jadvali, gradient tushish, ridge, lasso, daraxt, kuchaytirish, neyron tarmoq, logistik, Puasson, kvantil, Shapley qiymati).
- Tekshiruv: `python3 tools/verify_numbers.py` (statsmodels·scikit-learn bilan solishtirish), `python3 tools/check.py` (390·1280px, konsol xatolari), `python3 tools/test_practice.py` (amaliyot vazifalari hakamligi).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Bilimlar indeksi va soʻrov manbasi: `kg/` papkasi. Persona tekshiruvi: `docs/PERSONA_REVIEW.md`.

## Manbalar
The Architecture Series «Types of Regression Models», DataInterview «Regression Models»·«Linear Regression», MLTut «Regression Models», @mathemetica «Logistic & Softmax Regression», «Regression Algorithms in Machine Learning», eeanimation «Least-Squares Estimation», «Spearman Rank Correlation», «Multiple Regression Assumption #1 Linearity», Joshua Salami Peter «PCA», Insightforge «OLS», Matt Lee «Bugungi matematik intuitsiya», James va boshqalar (2013) va boshqalar.

Barcha raqamlar bu seriya uchun yaratilgan oʻquv misol maʼlumotlari bilan hisoblangan.

Muallif: Anisulin (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari

---

<a id="ru"></a>

# Конкурс регрессий и анализа — от одной прямой до семейства регрессий

Серия объяснений регрессии для тех, кто впервые встречается с матрицами и векторами. **Команда Дрозофилы** (стажёр Сия · X1 · X2) и **команда АбаБота** (стажёр Моа · ассистент Хару · X3) проводят шесть раундов конкурса регрессий, а **Доктор** судит. Общая мысль всех раундов одна: **сделать ошибку (остатки) как можно меньше и измерять её честно**.

| стр. | Содержание | Итоги раундов |
|---|---|---|
| [Оглавление](index.ru.html) | Две команды, правила конкурса, общая картина, словарь обозначений, исправления по исходным данным | — |
| [Часть 1 Проводим одну линию](part1_line.ru.html) | Главы 1~4: что такое регрессия, корреляции Пирсона и Спирмена, МНК, R² и RMSE | Победил АбаБот (МНК 19 : соединение двух точек 27) |
| [Часть 2 Много признаков и таблица результатов](part2_table.ru.html) | Главы 5~9: множественная регрессия, ŷ = Xβ и тень, таблица результатов (коэффициенты·SE·t·p), скорректированный R²·AIC, мультиколлинеарность·PCA | Победа дрозофилы (выбор по AIC 5,8 тыс. вон : 10 признаков 9,6 тыс. вон) |
| [Часть 3 Что говорят остатки](part3_resid.ru.html) | Главы 10~14: график остатков, гомоскедастичность·нормальность·независимость, логарифм и полиномы, выбросы, парадокс Симпсона | Победила дрозофила (квадратичная кривая 8 раз : прямая 18 раз) |
| [Часть 4 Спускаемся, находя сами](part4_learn.ru.html) | Главы 15~20: спуск по градиенту, скорость обучения, SGD, переобучение, гребень, лассо·эластичная сеть | Победил АбаБот (скорость обучения 0.5 : 0.03) |
| [Часть 5 Кривые модели и объяснения](part5_curve.ru.html) | Главы 21~25: деревья решений, лес·бустинг, KNN·SVR·нейросети, значения Шепли, SHAP против коэффициентов и остатков | アバボット勝ち (ブースティング0.42億 : 直線0.65億) |
| [Часть 6 Семейство регрессий](part6_family.ru.html) | Главы 26~30: логистическая, софтмакс, пуассон, квантили, панельная·многоуровневая·временной ряд | Финал: победила дрозофила → **итог 3 : 3** |
| [Полигон практики](practice/index.ru.html) | Магазин мороженого · агентство аренды · фабрика обучения · консультация о поступлении (12 миссий, автоматическая проверка) | — |

## Язык

Серия доступна на корейском оригинале и на шести иностранных языках.

- Как выбрать: в верхнем меню выберите язык или нажмите 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы зашли по адресу перевода, страница откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте к адресу `?lang=en` и т. п.
- Файлы языковых версий имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Как собрать
- Тексты лежат в `data/*.py` (по частям, общие персонажи·сокращения·источники), `python3 build.py` создаёт HTML.
- Данные: `python3 tools/gen.py assets/data.js` (учебные примеры с фиксированным зерном). Вычисления выполняет браузер: `assets/reg.js` (МНК·таблица результатов·спуск по градиенту·гребень·лассо·деревья·бустинг·нейросети·логистическая·пуассон·квантили·значения Шепли).
- Проверка: `python3 tools/verify_numbers.py` (сверка со statsmodels·scikit-learn), `python3 tools/check.py` (390·1280px, ошибки консоли), `python3 tools/test_practice.py` (проверка миссий полигона).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Исходники индекса знаний и пакетов запросов: папка `kg/`. Проверка персонажей: `docs/PERSONA_REVIEW.md`.

## Источники
The Architecture Series «Types of Regression Models», DataInterview «Regression Models» и «Linear Regression», MLTut «Regression Models», @mathemetica «Logistic & Softmax Regression», «Regression Algorithms in Machine Learning», eeanimation «Least-Squares Estimation», «Spearman Rank Correlation», «Multiple Regression Assumption #1 Linearity», Joshua Salami Peter «PCA», Insightforge «OLS», Matt Lee «Математическая интуиция дня», James и др. (2013) и другие.

Все числа рассчитаны по учебным данным, созданным специально для этой серии.

Автор — Ан Сансун (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo

---

<a id="vi"></a>

# Giải đấu hồi quy dự đoán·phân tích — Từ một đường thẳng đến cả gia đình hồi quy

Đây là loạt giải thích hồi quy dành cho người mới học ma trận và vectơ. **Đội Ruồi giấm** (thực tập sinh 1 Sia · X1 · X2) và **đội AbaBot** (thực tập sinh 2 Moa · trợ lý Haru · X3) thi đấu sáu vòng hồi quy, còn **Tiến sĩ** làm trọng tài. Ý tưởng xuyên suốt mọi vòng chỉ có một: **làm cho sai lệch (phần dư) nhỏ nhất, và đo đạc một cách trung thực**.

| trang | Nội dung | Kết quả các vòng |
|---|---|---|
| [Mục lục](index.vi.html) | Hai đội, luật thi đấu, bức tranh tổng thể, bảng ký hiệu, và các chỗ đã sửa theo dữ liệu gốc | — |
| [Phần 1 Kẻ một đường thẳng](part1_line.vi.html) | Chương 1~4: Hồi quy là gì, tương quan Pearson·Spearman, bình phương tối thiểu, R²·RMSE | AbaBot thắng (bình phương tối thiểu 19 : nối hai điểm 27) |
| [Phần 2 Nhiều tín hiệu và bảng kết quả](part2_table.vi.html) | Chương 5~9: Hồi quy đa biến, ŷ = Xβ và bóng, bảng kết quả (hệ số·SE·t·p), R² hiệu chỉnh·AIC, đa cộng tuyến·PCA | ショウジョウバエ勝ち (AIC選択 5.8万円 : 手がかり10個 9.6万円) |
| [Phần 3 Phần dư nói gì](part3_resid.vi.html) | Chương 10~14: Biểu đồ phần dư, đồng phương sai·chuẩn·độc lập, log·đa thức, điểm ảnh hưởng, nghịch lý Simpson | Ruồi giấm thắng (đường cong bậc hai 8 lần : đường thẳng 18 lần) |
| [Phần 4 Tự tìm đường xuống dốc](part4_learn.vi.html) | Chương 15~20: Hạ gradient, tốc độ học, SGD, quá khớp, ridge, lasso·elastic net | AbaBot thắng (tốc độ học 0,5 : 0,03) |
| [Phần 5 Mô hình đường cong và giải thích](part5_curve.vi.html) | Chương 21~25: Cây quyết định, rừng·boosting, KNN·SVR·mạng nơ-ron, giá trị Shapley, SHAP so với hệ số hồi quy·phần dư | アバボット勝ち (ブースティング0.42億 : 直線0.65億) |
| [Phần 6 Gia đình hồi quy](part6_family.vi.html) | Chương 26~30: Logistic, softmax, Poisson, phân vị, bảng·đa tầng·chuỗi thời gian | Chung kết: Ruồi giấm thắng → **chung cuộc 3 : 3** |
| [Phòng thực hành](practice/index.vi.html) | Quán kem · Văn phòng cho thuê · Nhà máy học · Phòng tư vấn đỗ (12 nhiệm vụ, tự chấm điểm) | — |

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: Dùng hộp 🌐 chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trong trình duyệt.
- Tự động chuyển: Khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Cách tạo
- Văn bản nằm trong `data/*.py` (lời thoại theo phần, nhân vật chung, viết tắt, tài liệu tham khảo), và `python3 build.py` tạo ra HTML.
- Dữ liệu tạo bằng `python3 tools/gen.py assets/data.js` (ví dụ giáo dục với hạt giống cố định). Việc tính toán do trình duyệt thực hiện: `assets/reg.js` (bình phương tối thiểu·bảng kết quả·hạ gradient·ridge·lasso·cây·boosting·mạng nơ-ron·logistic·Poisson·phân vị·giá trị Shapley).
- Kiểm tra: `python3 tools/verify_numbers.py` (đối chiếu với statsmodels·scikit-learn), `python3 tools/check.py` (390·1280px, lỗi console), `python3 tools/test_practice.py` (chấm nhiệm vụ phòng thực hành).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Chỉ mục tri thức và bản gốc gói yêu cầu: thư mục `kg/`. Kiểm tra nhân vật: `docs/PERSONA_REVIEW.md`.

## Tài liệu tham khảo
The Architecture Series 「Types of Regression Models」, DataInterview 「Regression Models」·「Linear Regression」, MLTut 「Regression Models」, @mathemetica 「Logistic & Softmax Regression」, 「Regression Algorithms in Machine Learning」, eeanimation 「Least-Squares Estimation」, 「Spearman Rank Correlation」, 「Multiple Regression Assumption #1 Linearity」, Joshua Salami Peter 「PCA」, Insightforge 「OLS」, Matt Lee 「Trực giác toán học hôm nay」, James và cộng sự (2013), v.v.

Mọi con số được tính từ dữ liệu ví dụ giáo dục do chính loạt bài này tạo ra.

Nội dung · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo

---

<a id="uz"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Regressiya bashorat va tahlil musobaqasi — bitta toʻgʻri chiziqdan regressiya oilasigacha

Matritsa va vektorlarni yangi oʻrganayotganlar uchun regressiya izohlar seriyasi. **Pashsha jamoasi** (stajyor 1 Sia · X1 · X2) va **AbaBot jamoasi** (stajyor 2 Moa · yordamchi Haru · X3) oltita raundli regressiya musobaqasida bellashadi, **doktor** hakam. Barcha raundlarda bir xil gʻoya: **xatoni (qoldiqni) eng kichik qilish va uni halol oʻlchash**.

| bet | Mazmun | Raund natijalari |
|---|---|---|
| [Mundarija](index.uz.html) | Ikki jamoa, musobaqa qoidalari, umumiy manzara, belgilar lugʻati, asl maʼlumotda tuzatilgan joylar | — |
| [1-qism Bitta chiziq chizish](part1_line.uz.html) | 1–4-boblar: regressiya nima, Pirson va Spirmen korrelyatsiyasi, eng kichik kvadratlar, R²·RMSE | AbaBot gʻolib (eng kichik kvadratlar 19 ta : ikki nuqta bogʻlash 27 ta) |
| [2-qism Bir nechta belgi va natijalar jadvali](part2_table.uz.html) | 5–9-boblar: koʻp oʻlchovli regressiya, ŷ = Xβ va soya, natijalar jadvali (koeffitsient·SE·t·p), tuzatilgan R²·AIC, multikollinearlik·PCA | Pashsha gʻolib (AIC tanlash 5,8 ming som : 10 ta belgi 9,6 ming som) |
| [3-qism Qoldiqlar nima deydi](part3_resid.uz.html) | 10–14-boblar: qoldiq grafiklari, dispersiya·normallik·mustaqillik, log·koʻphad, taʼsirchan nuqtalar, Simpson paradoksi | Pashsha gʻolib (ikkinchi darajali egri 8 marta : toʻgʻri chiziq 18 marta) |
| [4-qism Oʻzi topib pastga tushish](part4_learn.uz.html) | 15–20-boblar: gradient tushish, oʻrganish tezligi, SGD, haddan tashqari moslashish, ridge, lasso·elastic net | AbaBot gʻolib (oʻrganish tezligi 0,5 : 0,03) |
| [5-qism Egri modellar va tushuntirish](part5_curve.uz.html) | 21–25-boblar: qaror daraxti, oʻrmon·kuchaytirish, KNN·SVR·neyron tarmoq, Shapley qiymati, SHAP va regressiya koeffitsienti·qoldiq | 주판봇 승 (부스팅 0.42억 : 직선 0.65억) |
| [6-qism Regressiya oilasi](part6_family.uz.html) | 26–30-boblar: logistik, softmax, Puasson, kvantil, panel·koʻp darajali·vaqt qatori | Final: Pashsha gʻolib → **yakuniy 3 : 3** |
| [Amaliyot maydoni](practice/index.uz.html) | Muzqaymoq doʻkoni · Ijara idorasi · Oʻquv fabrikasi · Qabul maslahat xonasi (12 ta vazifa, avtomatik hakamlik) | — |

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilidagi versiyada koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash katagi yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi kirganingizda brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi versiyaga oʻtiladi. Tarjima manzili orqali kirsangiz, shu holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Qanday yasaladi
- Matnlar `data/*.py` (qismlar matni, umumiy belgilar·qisqartmalar·manbalar), `python3 build.py` esa HTML yasaydi.
- Maʼlumot: `python3 tools/gen.py assets/data.js` (doimiy urugʻli oʻquv misoli). Hisob-kitobni brauzer oʻzi bajaradi: `assets/reg.js` (eng kichik kvadratlar, natijalar jadvali, gradient tushish, ridge, lasso, daraxt, kuchaytirish, neyron tarmoq, logistik, Puasson, kvantil, Shapley qiymati).
- Tekshiruv: `python3 tools/verify_numbers.py` (statsmodels·scikit-learn bilan solishtirish), `python3 tools/check.py` (390·1280px, konsol xatolari), `python3 tools/test_practice.py` (amaliyot vazifalari hakamligi).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Bilimlar indeksi va soʻrov manbasi: `kg/` papkasi. Persona tekshiruvi: `docs/PERSONA_REVIEW.md`.

## Manbalar
The Architecture Series «Types of Regression Models», DataInterview «Regression Models»·«Linear Regression», MLTut «Regression Models», @mathemetica «Logistic & Softmax Regression», «Regression Algorithms in Machine Learning», eeanimation «Least-Squares Estimation», «Spearman Rank Correlation», «Multiple Regression Assumption #1 Linearity», Joshua Salami Peter «PCA», Insightforge «OLS», Matt Lee «Bugungi matematik intuitsiya», James va boshqalar (2013) va boshqalar.

Barcha raqamlar bu seriya uchun yaratilgan oʻquv misol maʼlumotlari bilan hisoblangan.

Muallif: Anisulin (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari

---

<a id="en"></a>

# Regression prediction and analysis competition — from one line to the family of regressions

This is a regression explainer series for people learning matrices and vectors for the first time. The **Fruit Fly team** (Intern1 Sia · X1 · X2) and the **AbaBot team** (Intern2 Moa · Assistant Haru · X3) compete in six rounds of regression matches, with the **Doctor** as referee. The one idea running through every round is **make the misses (residuals) as small as possible, and measure them honestly**.

| pages | Content | Round results |
|---|---|---|
| [Contents](index.en.html) | The two teams, match rules, the big picture, a symbol guide, and corrections made to the source material | — |
| [Part 1 Drawing one line](part1_line.en.html) | Chapters 1–4: what regression is, Pearson and Spearman correlation, least squares, R² and RMSE | AbaBot wins (least squares 19 : connect-two-points 27) |
| [Part 2 Many clues and the results table](part2_table.en.html) | Chapters 5–9: multiple regression, ŷ = Xβ and its shadow, the results table (coefficient, SE, t, p), adjusted R² and AIC, multicollinearity and PCA | Fruit Fly wins (AIC selection ₩58,000 : 10 clues ₩96,000) |
| [Part 3 What residuals say](part3_resid.en.html) | Chapters 10–14: residual plots, equal variance, normality, independence, logs and polynomials, influential points, Simpson's paradox | Fruit Fly wins (quadratic curve 8 times : straight line 18 times) |
| [Part 4 Finding the way down by yourself](part4_learn.en.html) | Chapters 15–20: gradient descent, learning rate, SGD, overfitting, ridge, lasso and elastic net | AbaBot wins (learning rate 0.5 : 0.03) |
| [Part 5 Curved models and explanation](part5_curve.en.html) | Chapters 21–25: decision trees, forests and boosting, KNN, SVR and neural networks, Shapley values, SHAP vs regression coefficients and residuals | 주판봇 승 (부스팅 0.42억 : 직선 0.65억) |
| [Part 6 The regression family](part6_family.en.html) | Chapters 26–30: logistic, softmax, Poisson, quantile, panel, multilevel, time series | Final: Fruit Fly wins → **overall 3 : 3** |
| [Practice lab](practice/index.en.html) | Ice cream shop · Rental office · Learning factory · Pass counseling room (12 missions, automatically judged) | — |

## Language

This series is available in the original Korean and six translated editions.

- How to choose: use the 🌐 language selector at the top of the menu, or the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is a supported language, it moves you to that language edition. If you enter through a translated address, it opens as is.
- Add `?lang=en` or similar to the end of the URL to open that language directly.
- Translated files are named in the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | View |
|---|---|---|
| 한국어 | `index.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## How it is built
- The text is in `data/*.py` (per-part text, shared characters, abbreviations, and references). `python3 build.py` generates the HTML.
- Data is generated by `python3 tools/gen.py assets/data.js` (educational examples with a fixed seed). Calculations are done directly in the browser: `assets/reg.js` (least squares, results table, gradient descent, ridge, lasso, trees, boosting, neural networks, logistic, Poisson, quantile, Shapley values).
- Checks: `python3 tools/verify_numbers.py` (compares with statsmodels and scikit-learn), `python3 tools/check.py` (390 and 1280 px, console errors), `python3 tools/test_practice.py` (practice lab mission judging).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Knowledge index and bundle sources: the `kg/` folder. Persona review: `docs/PERSONA_REVIEW.md`.

## References
The Architecture Series "Types of Regression Models", DataInterview "Regression Models" and "Linear Regression", MLTut "Regression Models", @mathemetica "Logistic & Softmax Regression", "Regression Algorithms in Machine Learning", eeanimation "Least-Squares Estimation" and "Spearman Rank Correlation", "Multiple Regression Assumption #1 Linearity", Joshua Salami Peter "PCA", Insightforge "OLS", Matt Lee "Today's Mathematical Intuition", James et al. (2013), and others.

All numbers were calculated from educational example data created for this series.

Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc.

---

<a id="zh"></a>

# 回归预测·分析大赛 — 从一条直线到回归家族

这是一套为初学矩阵与向量的读者准备的回归解说系列。**果蝇队**（实习生1 西娅 · X1 · X2）与**算盘宝队**（实习生2 茉雅 · 助手 Haru · X3）进行六轮回归比赛，**博士**担任裁判。所有回合共通的想法只有一个：**把误差（残差）降到最小，并诚实地衡量它**。

| 页 | 内容 | 各轮结果 |
|---|---|---|
| [目录](index.zh.html) | 两队、比赛规则、整体概览、符号词典，以及原始资料中已修正之处 | — |
| [第 1 部分 画一条线](part1_line.zh.html) | 第 1~4 章：什么是回归、皮尔逊与斯皮尔曼相关、最小二乘、R²·RMSE | 算盘宝胜（最小二乘 19 个：两点连线 27 个） |
| [第 2 部分 多个线索与结果表](part2_table.zh.html) | 第 5~9 章：多元回归、ŷ = Xβ 与影子、结果表（系数·SE·t·p）、调整 R²·AIC、多重共线性·PCA | 果蝇胜（AIC 选择 5.8 万元：10 个线索 9.6 万元） |
| [第 3 部分 残差在说什么](part3_resid.zh.html) | 第 10~14 章：残差图、等方差·正态性·独立性、对数·多项式、影响点、辛普森悖论 | 果蝇胜（二次曲线 8 次：直线 18 次） |
| [第 4 部分 自己找下坡](part4_learn.zh.html) | 第 15~20 章：梯度下降、学习率、SGD、过拟合、岭回归、Lasso·弹性网 | 算盘宝胜（学习率 0.5：0.03） |
| [第 5 部分 曲线模型与解释](part5_curve.zh.html) | 第 21~25 章：决策树、森林·提升、KNN·SVR·神经网络、Shapley 值、SHAP 对回归系数·残差 | 算盘宝胜（提升 0.42 亿：直线 0.65 亿） |
| [第 6 部分 回归家族](part6_family.zh.html) | 第 26~30 章：逻辑回归、softmax、泊松、分位数、面板·多层·时间序列 | 决赛 果蝇胜 → **最终 3 : 3** |
| [实战练习场](practice/index.zh.html) | 冰淇淋店 · 月租事务所 · 学习工厂 · 录取咨询室（12 项任务，自动判定） | — |

## 语言

本系列可以用韩语原版以及 6 种外语版本阅读。

- 选择方法：点击页面最上方菜单中的 🌐 语言选择框，或右下角的 🌐 横幅即可选择。所选语言会被浏览器记住。
- 自动切换：首次进入韩语页面时，若浏览器语言为受支持的语言，会自动切换到该语言版本。若直接打开译文网址，则会照原样打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 制作方法
- 文案位于 `data/*.py`（各部分文案、共通角色·缩写·参考资料），`python3 build.py` 生成 HTML。
- 数据由 `python3 tools/gen.py assets/data.js` 生成（固定种子的教学示例）。计算由浏览器直接完成：`assets/reg.js`（最小二乘·结果表·梯度下降·岭·Lasso·树·提升·神经网络·逻辑·泊松·分位数·Shapley 值）。
- 检查：`python3 tools/verify_numbers.py`（与 statsmodels·scikit-learn 对照），`python3 tools/check.py`（390·1280px，控制台错误），`python3 tools/test_practice.py`（练习场任务判定）。
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- 知识索引·请求包原始文件：`kg/` 文件夹。人物性格检查：`docs/PERSONA_REVIEW.md`。

## 参考资料
The Architecture Series「Types of Regression Models」，DataInterview「Regression Models」「Linear Regression」，MLTut「Regression Models」，@mathemetica「Logistic & Softmax Regression」，「Regression Algorithms in Machine Learning」，eeanimation「Least-Squares Estimation」「Spearman Rank Correlation」「Multiple Regression Assumption #1 Linearity」，Joshua Salami Peter「PCA」，Insightforge「OLS」，Matt Lee「今日的数学直觉」，James 等 (2013) 等。

所有数字均由为本系列专门制作的教学示例数据计算得出。

文 · 安尚善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo 公司 CEO

---

<a id="ja"></a>

# 回帰予測・分析大会 — 一本の直線から回帰の家族まで

行列・ベクトルを初めて学ぶ方のための回帰解説シリーズです。**ショウジョウバエチーム**(インターン1 シア · X1 · X2)と**アバボットチーム**(インターン2 モア · 助手 ハル · X3)が6ラウンドの回帰大会を戦い、**博士**が審判を務めます。すべてのラウンドに共通して流れる考えは一つ、**はずれ(残差)を最も小さく、そして正直に測ること**です。

| ページ | 内容 | ラウンドの結果 |
|---|---|---|
| [目次](index.ja.html) | 二つのチーム、大会のルール、全体像、記号辞典、原データから直したところ | — |
| [パート1 直線を一本引く](part1_line.ja.html) | 第1〜4章: 回帰とは、ピアソン・スピアマンの相関、最小二乗、R²・RMSE | アバボット勝ち (最小二乗19個 : 二点結び27個) |
| [パート2 手がかり複数と結果表](part2_table.ja.html) | 第5〜9章: 重回帰、ŷ = Xβ と影、結果表(係数・SE・t・p)、自由度調整R²・AIC、多重共線性・PCA | ショウジョウバエ勝ち (AIC選択 5.8万円 : 手がかり10個 9.6万円) |
| [パート3 残差が言うこと](part3_resid.ja.html) | 第10〜14章: 残差のグラフ、等分散・正規性・独立、対数・多項式、影響点、シンプソンのパラドックス | ショウジョウバエ勝ち (二次曲線8回 : 直線18回) |
| [パート4 自分で見つけて下る](part4_learn.ja.html) | 第15〜20章: 勾配降下、学習率、SGD、過学習、リッジ、ラッソ・エラスティックネット | アバボット勝ち (学習率0.5 : 0.03) |
| [パート5 曲線モデルと説明](part5_curve.ja.html) | 第21〜25章: 決定木、森・ブースティング、KNN・SVR・ニューラルネット、シャープレイ値、SHAP 対 回帰係数・残差 | アバボット勝ち (ブースティング0.42億 : 直線0.65億) |
| [パート6 回帰の家族](part6_family.ja.html) | 第26〜30章: ロジスティック、ソフトマックス、ポアソン、分位点、パネル・多層・時系列 | 決勝 ショウジョウバエ勝ち → **最終 3 : 3** |
| [実戦演習場](practice/index.ja.html) | アイスクリーム店 · 家賃事務所 · 学習工場 · 合格相談室 (課題12個、自動判定) | — |

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版へ移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 作り方
- 文言は `data/*.py`(パートごとの文言、共通のキャラクター・略語・参考資料)に書き、`python3 build.py` がHTMLを作ります。
- データは `python3 tools/gen.py assets/data.js`(固定の種による教育用の例)。計算はブラウザが直接行います: `assets/reg.js`(最小二乗・結果表・勾配降下・リッジ・ラッソ・木・ブースティング・ニューラルネット・ロジスティック・ポアソン・分位点・シャープレイ値)。
- 点検: `python3 tools/verify_numbers.py`(statsmodels・scikit-learnと照合)、`python3 tools/check.py`(390・1280px、コンソールエラー)、`python3 tools/test_practice.py`(演習場の課題判定)。
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- 知識索引・依頼の束の原本: `kg/` フォルダ。ペルソナ検査: `docs/PERSONA_REVIEW.md`。

## 参考資料
The Architecture Series 「Types of Regression Models」、DataInterview 「Regression Models」・「Linear Regression」、MLTut 「Regression Models」、@mathemetica 「Logistic & Softmax Regression」、「Regression Algorithms in Machine Learning」、eeanimation 「Least-Squares Estimation」、「Spearman Rank Correlation」、「Multiple Regression Assumption #1 Linearity」、Joshua Salami Peter 「PCA」、Insightforge 「OLS」、Matt Lee 「今日の数学的直観」、James ら (2013) など。

数字はすべてこのシリーズのために作った教育用の例データで計算しました。

文 · 安相善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (株)M-Robo 代表

---

<a id="uz"></a>

# Regressiya bashorat va tahlil musobaqasi — bitta toʻgʻri chiziqdan regressiya oilasigacha

Matritsa va vektorlarni yangi oʻrganayotganlar uchun regressiya izohlar seriyasi. **Pashsha jamoasi** (stajyor 1 Sia · X1 · X2) va **AbaBot jamoasi** (stajyor 2 Moa · yordamchi Haru · X3) oltita raundli regressiya musobaqasida bellashadi, **doktor** hakam. Barcha raundlarda bir xil gʻoya: **xatoni (qoldiqni) eng kichik qilish va uni halol oʻlchash**.

| bet | Mazmun | Raund natijalari |
|---|---|---|
| [Mundarija](index.uz.html) | Ikki jamoa, musobaqa qoidalari, umumiy manzara, belgilar lugʻati, asl maʼlumotda tuzatilgan joylar | — |
| [1-qism Bitta chiziq chizish](part1_line.uz.html) | 1–4-boblar: regressiya nima, Pirson va Spirmen korrelyatsiyasi, eng kichik kvadratlar, R²·RMSE | AbaBot gʻolib (eng kichik kvadratlar 19 ta : ikki nuqta bogʻlash 27 ta) |
| [2-qism Bir nechta belgi va natijalar jadvali](part2_table.uz.html) | 5–9-boblar: koʻp oʻlchovli regressiya, ŷ = Xβ va soya, natijalar jadvali (koeffitsient·SE·t·p), tuzatilgan R²·AIC, multikollinearlik·PCA | Pashsha gʻolib (AIC tanlash 5,8 ming som : 10 ta belgi 9,6 ming som) |
| [3-qism Qoldiqlar nima deydi](part3_resid.uz.html) | 10–14-boblar: qoldiq grafiklari, dispersiya·normallik·mustaqillik, log·koʻphad, taʼsirchan nuqtalar, Simpson paradoksi | Pashsha gʻolib (ikkinchi darajali egri 8 marta : toʻgʻri chiziq 18 marta) |
| [4-qism Oʻzi topib pastga tushish](part4_learn.uz.html) | 15–20-boblar: gradient tushish, oʻrganish tezligi, SGD, haddan tashqari moslashish, ridge, lasso·elastic net | AbaBot gʻolib (oʻrganish tezligi 0,5 : 0,03) |
| [5-qism Egri modellar va tushuntirish](part5_curve.uz.html) | 21–25-boblar: qaror daraxti, oʻrmon·kuchaytirish, KNN·SVR·neyron tarmoq, Shapley qiymati, SHAP va regressiya koeffitsienti·qoldiq | 주판봇 승 (부스팅 0.42억 : 직선 0.65억) |
| [6-qism Regressiya oilasi](part6_family.uz.html) | 26–30-boblar: logistik, softmax, Puasson, kvantil, panel·koʻp darajali·vaqt qatori | Final: Pashsha gʻolib → **yakuniy 3 : 3** |
| [Amaliyot maydoni](practice/index.uz.html) | Muzqaymoq doʻkoni · Ijara idorasi · Oʻquv fabrikasi · Qabul maslahat xonasi (12 ta vazifa, avtomatik hakamlik) | — |

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilidagi versiyada koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash katagi yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi kirganingizda brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi versiyaga oʻtiladi. Tarjima manzili orqali kirsangiz, shu holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Qanday yasaladi
- Matnlar `data/*.py` (qismlar matni, umumiy belgilar·qisqartmalar·manbalar), `python3 build.py` esa HTML yasaydi.
- Maʼlumot: `python3 tools/gen.py assets/data.js` (doimiy urugʻli oʻquv misoli). Hisob-kitobni brauzer oʻzi bajaradi: `assets/reg.js` (eng kichik kvadratlar, natijalar jadvali, gradient tushish, ridge, lasso, daraxt, kuchaytirish, neyron tarmoq, logistik, Puasson, kvantil, Shapley qiymati).
- Tekshiruv: `python3 tools/verify_numbers.py` (statsmodels·scikit-learn bilan solishtirish), `python3 tools/check.py` (390·1280px, konsol xatolari), `python3 tools/test_practice.py` (amaliyot vazifalari hakamligi).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Bilimlar indeksi va soʻrov manbasi: `kg/` papkasi. Persona tekshiruvi: `docs/PERSONA_REVIEW.md`.

## Manbalar
The Architecture Series «Types of Regression Models», DataInterview «Regression Models»·«Linear Regression», MLTut «Regression Models», @mathemetica «Logistic & Softmax Regression», «Regression Algorithms in Machine Learning», eeanimation «Least-Squares Estimation», «Spearman Rank Correlation», «Multiple Regression Assumption #1 Linearity», Joshua Salami Peter «PCA», Insightforge «OLS», Matt Lee «Bugungi matematik intuitsiya», James va boshqalar (2013) va boshqalar.

Barcha raqamlar bu seriya uchun yaratilgan oʻquv misol maʼlumotlari bilan hisoblangan.

Muallif: Anisulin (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari

---

<a id="ru"></a>

# Конкурс регрессий и анализа — от одной прямой до семейства регрессий

Серия объяснений регрессии для тех, кто впервые встречается с матрицами и векторами. **Команда Дрозофилы** (стажёр Сия · X1 · X2) и **команда АбаБота** (стажёр Моа · ассистент Хару · X3) проводят шесть раундов конкурса регрессий, а **Доктор** судит. Общая мысль всех раундов одна: **сделать ошибку (остатки) как можно меньше и измерять её честно**.

| стр. | Содержание | Итоги раундов |
|---|---|---|
| [Оглавление](index.ru.html) | Две команды, правила конкурса, общая картина, словарь обозначений, исправления по исходным данным | — |
| [Часть 1 Проводим одну линию](part1_line.ru.html) | Главы 1~4: что такое регрессия, корреляции Пирсона и Спирмена, МНК, R² и RMSE | Победил АбаБот (МНК 19 : соединение двух точек 27) |
| [Часть 2 Много признаков и таблица результатов](part2_table.ru.html) | Главы 5~9: множественная регрессия, ŷ = Xβ и тень, таблица результатов (коэффициенты·SE·t·p), скорректированный R²·AIC, мультиколлинеарность·PCA | Победа дрозофилы (выбор по AIC 5,8 тыс. вон : 10 признаков 9,6 тыс. вон) |
| [Часть 3 Что говорят остатки](part3_resid.ru.html) | Главы 10~14: график остатков, гомоскедастичность·нормальность·независимость, логарифм и полиномы, выбросы, парадокс Симпсона | Победила дрозофила (квадратичная кривая 8 раз : прямая 18 раз) |
| [Часть 4 Спускаемся, находя сами](part4_learn.ru.html) | Главы 15~20: спуск по градиенту, скорость обучения, SGD, переобучение, гребень, лассо·эластичная сеть | Победил АбаБот (скорость обучения 0.5 : 0.03) |
| [Часть 5 Кривые модели и объяснения](part5_curve.ru.html) | Главы 21~25: деревья решений, лес·бустинг, KNN·SVR·нейросети, значения Шепли, SHAP против коэффициентов и остатков | 주판봇 승 (부스팅 0.42억 : 직선 0.65억) |
| [Часть 6 Семейство регрессий](part6_family.ru.html) | Главы 26~30: логистическая, софтмакс, пуассон, квантили, панельная·многоуровневая·временной ряд | Финал: победила дрозофила → **итог 3 : 3** |
| [Полигон практики](practice/index.ru.html) | Магазин мороженого · агентство аренды · фабрика обучения · консультация о поступлении (12 миссий, автоматическая проверка) | — |

## Язык

Серия доступна на корейском оригинале и на шести иностранных языках.

- Как выбрать: в верхнем меню выберите язык или нажмите 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы зашли по адресу перевода, страница откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте к адресу `?lang=en` и т. п.
- Файлы языковых версий имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Как собрать
- Тексты лежат в `data/*.py` (по частям, общие персонажи·сокращения·источники), `python3 build.py` создаёт HTML.
- Данные: `python3 tools/gen.py assets/data.js` (учебные примеры с фиксированным зерном). Вычисления выполняет браузер: `assets/reg.js` (МНК·таблица результатов·спуск по градиенту·гребень·лассо·деревья·бустинг·нейросети·логистическая·пуассон·квантили·значения Шепли).
- Проверка: `python3 tools/verify_numbers.py` (сверка со statsmodels·scikit-learn), `python3 tools/check.py` (390·1280px, ошибки консоли), `python3 tools/test_practice.py` (проверка миссий полигона).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Исходники индекса знаний и пакетов запросов: папка `kg/`. Проверка персонажей: `docs/PERSONA_REVIEW.md`.

## Источники
The Architecture Series «Types of Regression Models», DataInterview «Regression Models» и «Linear Regression», MLTut «Regression Models», @mathemetica «Logistic & Softmax Regression», «Regression Algorithms in Machine Learning», eeanimation «Least-Squares Estimation», «Spearman Rank Correlation», «Multiple Regression Assumption #1 Linearity», Joshua Salami Peter «PCA», Insightforge «OLS», Matt Lee «Математическая интуиция дня», James и др. (2013) и другие.

Все числа рассчитаны по учебным данным, созданным специально для этой серии.

Автор — Ан Сансун (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo

---

<a id="vi"></a>

# Giải đấu hồi quy dự đoán·phân tích — Từ một đường thẳng đến cả gia đình hồi quy

Đây là loạt giải thích hồi quy dành cho người mới học ma trận và vectơ. **Đội Ruồi giấm** (thực tập sinh 1 Sia · X1 · X2) và **đội AbaBot** (thực tập sinh 2 Moa · trợ lý Haru · X3) thi đấu sáu vòng hồi quy, còn **Tiến sĩ** làm trọng tài. Ý tưởng xuyên suốt mọi vòng chỉ có một: **làm cho sai lệch (phần dư) nhỏ nhất, và đo đạc một cách trung thực**.

| trang | Nội dung | Kết quả các vòng |
|---|---|---|
| [Mục lục](index.vi.html) | Hai đội, luật thi đấu, bức tranh tổng thể, bảng ký hiệu, và các chỗ đã sửa theo dữ liệu gốc | — |
| [Phần 1 Kẻ một đường thẳng](part1_line.vi.html) | Chương 1~4: Hồi quy là gì, tương quan Pearson·Spearman, bình phương tối thiểu, R²·RMSE | AbaBot thắng (bình phương tối thiểu 19 : nối hai điểm 27) |
| [Phần 2 Nhiều tín hiệu và bảng kết quả](part2_table.vi.html) | Chương 5~9: Hồi quy đa biến, ŷ = Xβ và bóng, bảng kết quả (hệ số·SE·t·p), R² hiệu chỉnh·AIC, đa cộng tuyến·PCA | Pashsha gʻolib (AIC tanlash 5,8 ming som : 10 ta belgi 9,6 ming som) |
| [Phần 3 Phần dư nói gì](part3_resid.vi.html) | Chương 10~14: Biểu đồ phần dư, đồng phương sai·chuẩn·độc lập, log·đa thức, điểm ảnh hưởng, nghịch lý Simpson | Ruồi giấm thắng (đường cong bậc hai 8 lần : đường thẳng 18 lần) |
| [Phần 4 Tự tìm đường xuống dốc](part4_learn.vi.html) | Chương 15~20: Hạ gradient, tốc độ học, SGD, quá khớp, ridge, lasso·elastic net | AbaBot thắng (tốc độ học 0,5 : 0,03) |
| [Phần 5 Mô hình đường cong và giải thích](part5_curve.vi.html) | Chương 21~25: Cây quyết định, rừng·boosting, KNN·SVR·mạng nơ-ron, giá trị Shapley, SHAP so với hệ số hồi quy·phần dư | 주판봇 승 (부스팅 0.42억 : 직선 0.65억) |
| [Phần 6 Gia đình hồi quy](part6_family.vi.html) | Chương 26~30: Logistic, softmax, Poisson, phân vị, bảng·đa tầng·chuỗi thời gian | Chung kết: Ruồi giấm thắng → **chung cuộc 3 : 3** |
| [Phòng thực hành](practice/index.vi.html) | Quán kem · Văn phòng cho thuê · Nhà máy học · Phòng tư vấn đỗ (12 nhiệm vụ, tự chấm điểm) | — |

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: Dùng hộp 🌐 chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trong trình duyệt.
- Tự động chuyển: Khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Cách tạo
- Văn bản nằm trong `data/*.py` (lời thoại theo phần, nhân vật chung, viết tắt, tài liệu tham khảo), và `python3 build.py` tạo ra HTML.
- Dữ liệu tạo bằng `python3 tools/gen.py assets/data.js` (ví dụ giáo dục với hạt giống cố định). Việc tính toán do trình duyệt thực hiện: `assets/reg.js` (bình phương tối thiểu·bảng kết quả·hạ gradient·ridge·lasso·cây·boosting·mạng nơ-ron·logistic·Poisson·phân vị·giá trị Shapley).
- Kiểm tra: `python3 tools/verify_numbers.py` (đối chiếu với statsmodels·scikit-learn), `python3 tools/check.py` (390·1280px, lỗi console), `python3 tools/test_practice.py` (chấm nhiệm vụ phòng thực hành).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Chỉ mục tri thức và bản gốc gói yêu cầu: thư mục `kg/`. Kiểm tra nhân vật: `docs/PERSONA_REVIEW.md`.

## Tài liệu tham khảo
The Architecture Series 「Types of Regression Models」, DataInterview 「Regression Models」·「Linear Regression」, MLTut 「Regression Models」, @mathemetica 「Logistic & Softmax Regression」, 「Regression Algorithms in Machine Learning」, eeanimation 「Least-Squares Estimation」, 「Spearman Rank Correlation」, 「Multiple Regression Assumption #1 Linearity」, Joshua Salami Peter 「PCA」, Insightforge 「OLS」, Matt Lee 「Trực giác toán học hôm nay」, James và cộng sự (2013), v.v.

Mọi con số được tính từ dữ liệu ví dụ giáo dục do chính loạt bài này tạo ra.

Nội dung · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo

---

<a id="ru"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Конкурс регрессий и анализа — от одной прямой до семейства регрессий

Серия объяснений регрессии для тех, кто впервые встречается с матрицами и векторами. **Команда Дрозофилы** (стажёр Сия · X1 · X2) и **команда АбаБота** (стажёр Моа · ассистент Хару · X3) проводят шесть раундов конкурса регрессий, а **Доктор** судит. Общая мысль всех раундов одна: **сделать ошибку (остатки) как можно меньше и измерять её честно**.

| стр. | Содержание | Итоги раундов |
|---|---|---|
| [Оглавление](index.ru.html) | Две команды, правила конкурса, общая картина, словарь обозначений, исправления по исходным данным | — |
| [Часть 1 Проводим одну линию](part1_line.ru.html) | Главы 1~4: что такое регрессия, корреляции Пирсона и Спирмена, МНК, R² и RMSE | Победил АбаБот (МНК 19 : соединение двух точек 27) |
| [Часть 2 Много признаков и таблица результатов](part2_table.ru.html) | Главы 5~9: множественная регрессия, ŷ = Xβ и тень, таблица результатов (коэффициенты·SE·t·p), скорректированный R²·AIC, мультиколлинеарность·PCA | Победа дрозофилы (выбор по AIC 5,8 тыс. вон : 10 признаков 9,6 тыс. вон) |
| [Часть 3 Что говорят остатки](part3_resid.ru.html) | Главы 10~14: график остатков, гомоскедастичность·нормальность·независимость, логарифм и полиномы, выбросы, парадокс Симпсона | Победила дрозофила (квадратичная кривая 8 раз : прямая 18 раз) |
| [Часть 4 Спускаемся, находя сами](part4_learn.ru.html) | Главы 15~20: спуск по градиенту, скорость обучения, SGD, переобучение, гребень, лассо·эластичная сеть | Победил АбаБот (скорость обучения 0.5 : 0.03) |
| [Часть 5 Кривые модели и объяснения](part5_curve.ru.html) | Главы 21~25: деревья решений, лес·бустинг, KNN·SVR·нейросети, значения Шепли, SHAP против коэффициентов и остатков | 주판봇 승 (부스팅 0.42억 : 직선 0.65억) |
| [Часть 6 Семейство регрессий](part6_family.ru.html) | Главы 26~30: логистическая, софтмакс, пуассон, квантили, панельная·многоуровневая·временной ряд | Финал: победила дрозофила → **итог 3 : 3** |
| [Полигон практики](practice/index.ru.html) | Магазин мороженого · агентство аренды · фабрика обучения · консультация о поступлении (12 миссий, автоматическая проверка) | — |

## Язык

Серия доступна на корейском оригинале и на шести иностранных языках.

- Как выбрать: в верхнем меню выберите язык или нажмите 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы зашли по адресу перевода, страница откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте к адресу `?lang=en` и т. п.
- Файлы языковых версий имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Как собрать
- Тексты лежат в `data/*.py` (по частям, общие персонажи·сокращения·источники), `python3 build.py` создаёт HTML.
- Данные: `python3 tools/gen.py assets/data.js` (учебные примеры с фиксированным зерном). Вычисления выполняет браузер: `assets/reg.js` (МНК·таблица результатов·спуск по градиенту·гребень·лассо·деревья·бустинг·нейросети·логистическая·пуассон·квантили·значения Шепли).
- Проверка: `python3 tools/verify_numbers.py` (сверка со statsmodels·scikit-learn), `python3 tools/check.py` (390·1280px, ошибки консоли), `python3 tools/test_practice.py` (проверка миссий полигона).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Исходники индекса знаний и пакетов запросов: папка `kg/`. Проверка персонажей: `docs/PERSONA_REVIEW.md`.

## Источники
The Architecture Series «Types of Regression Models», DataInterview «Regression Models» и «Linear Regression», MLTut «Regression Models», @mathemetica «Logistic & Softmax Regression», «Regression Algorithms in Machine Learning», eeanimation «Least-Squares Estimation», «Spearman Rank Correlation», «Multiple Regression Assumption #1 Linearity», Joshua Salami Peter «PCA», Insightforge «OLS», Matt Lee «Математическая интуиция дня», James и др. (2013) и другие.

Все числа рассчитаны по учебным данным, созданным специально для этой серии.

Автор — Ан Сансун (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo

---

<a id="en"></a>

# Regression prediction and analysis competition — from one line to the family of regressions

This is a regression explainer series for people learning matrices and vectors for the first time. The **Fruit Fly team** (Intern1 Sia · X1 · X2) and the **AbaBot team** (Intern2 Moa · Assistant Haru · X3) compete in six rounds of regression matches, with the **Doctor** as referee. The one idea running through every round is **make the misses (residuals) as small as possible, and measure them honestly**.

| pages | Content | Round results |
|---|---|---|
| [Contents](index.en.html) | The two teams, match rules, the big picture, a symbol guide, and corrections made to the source material | — |
| [Part 1 Drawing one line](part1_line.en.html) | Chapters 1–4: what regression is, Pearson and Spearman correlation, least squares, R² and RMSE | AbaBot wins (least squares 19 : connect-two-points 27) |
| [Part 2 Many clues and the results table](part2_table.en.html) | Chapters 5–9: multiple regression, ŷ = Xβ and its shadow, the results table (coefficient, SE, t, p), adjusted R² and AIC, multicollinearity and PCA | Fruit Fly wins (AIC selection ₩58,000 : 10 clues ₩96,000) |
| [Part 3 What residuals say](part3_resid.en.html) | Chapters 10–14: residual plots, equal variance, normality, independence, logs and polynomials, influential points, Simpson's paradox | Fruit Fly wins (quadratic curve 8 times : straight line 18 times) |
| [Part 4 Finding the way down by yourself](part4_learn.en.html) | Chapters 15–20: gradient descent, learning rate, SGD, overfitting, ridge, lasso and elastic net | AbaBot wins (learning rate 0.5 : 0.03) |
| [Part 5 Curved models and explanation](part5_curve.en.html) | Chapters 21–25: decision trees, forests and boosting, KNN, SVR and neural networks, Shapley values, SHAP vs regression coefficients and residuals | 주판봇 승 (부스팅 0.42억 : 직선 0.65억) |
| [Part 6 The regression family](part6_family.en.html) | Chapters 26–30: logistic, softmax, Poisson, quantile, panel, multilevel, time series | Final: Fruit Fly wins → **overall 3 : 3** |
| [Practice lab](practice/index.en.html) | Ice cream shop · Rental office · Learning factory · Pass counseling room (12 missions, automatically judged) | — |

## Language

This series is available in the original Korean and six translated editions.

- How to choose: use the 🌐 language selector at the top of the menu, or the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is a supported language, it moves you to that language edition. If you enter through a translated address, it opens as is.
- Add `?lang=en` or similar to the end of the URL to open that language directly.
- Translated files are named in the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | View |
|---|---|---|
| 한국어 | `index.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## How it is built
- The text is in `data/*.py` (per-part text, shared characters, abbreviations, and references). `python3 build.py` generates the HTML.
- Data is generated by `python3 tools/gen.py assets/data.js` (educational examples with a fixed seed). Calculations are done directly in the browser: `assets/reg.js` (least squares, results table, gradient descent, ridge, lasso, trees, boosting, neural networks, logistic, Poisson, quantile, Shapley values).
- Checks: `python3 tools/verify_numbers.py` (compares with statsmodels and scikit-learn), `python3 tools/check.py` (390 and 1280 px, console errors), `python3 tools/test_practice.py` (practice lab mission judging).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Knowledge index and bundle sources: the `kg/` folder. Persona review: `docs/PERSONA_REVIEW.md`.

## References
The Architecture Series "Types of Regression Models", DataInterview "Regression Models" and "Linear Regression", MLTut "Regression Models", @mathemetica "Logistic & Softmax Regression", "Regression Algorithms in Machine Learning", eeanimation "Least-Squares Estimation" and "Spearman Rank Correlation", "Multiple Regression Assumption #1 Linearity", Joshua Salami Peter "PCA", Insightforge "OLS", Matt Lee "Today's Mathematical Intuition", James et al. (2013), and others.

All numbers were calculated from educational example data created for this series.

Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc.

---

<a id="zh"></a>

# 回归预测·分析大赛 — 从一条直线到回归家族

这是一套为初学矩阵与向量的读者准备的回归解说系列。**果蝇队**（实习生1 西娅 · X1 · X2）与**算盘宝队**（实习生2 茉雅 · 助手 Haru · X3）进行六轮回归比赛，**博士**担任裁判。所有回合共通的想法只有一个：**把误差（残差）降到最小，并诚实地衡量它**。

| 页 | 内容 | 各轮结果 |
|---|---|---|
| [目录](index.zh.html) | 两队、比赛规则、整体概览、符号词典，以及原始资料中已修正之处 | — |
| [第 1 部分 画一条线](part1_line.zh.html) | 第 1~4 章：什么是回归、皮尔逊与斯皮尔曼相关、最小二乘、R²·RMSE | 算盘宝胜（最小二乘 19 个：两点连线 27 个） |
| [第 2 部分 多个线索与结果表](part2_table.zh.html) | 第 5~9 章：多元回归、ŷ = Xβ 与影子、结果表（系数·SE·t·p）、调整 R²·AIC、多重共线性·PCA | 果蝇胜（AIC 选择 5.8 万元：10 个线索 9.6 万元） |
| [第 3 部分 残差在说什么](part3_resid.zh.html) | 第 10~14 章：残差图、等方差·正态性·独立性、对数·多项式、影响点、辛普森悖论 | 果蝇胜（二次曲线 8 次：直线 18 次） |
| [第 4 部分 自己找下坡](part4_learn.zh.html) | 第 15~20 章：梯度下降、学习率、SGD、过拟合、岭回归、Lasso·弹性网 | 算盘宝胜（学习率 0.5：0.03） |
| [第 5 部分 曲线模型与解释](part5_curve.zh.html) | 第 21~25 章：决策树、森林·提升、KNN·SVR·神经网络、Shapley 值、SHAP 对回归系数·残差 | 算盘宝胜（提升 0.42 亿：直线 0.65 亿） |
| [第 6 部分 回归家族](part6_family.zh.html) | 第 26~30 章：逻辑回归、softmax、泊松、分位数、面板·多层·时间序列 | 决赛 果蝇胜 → **最终 3 : 3** |
| [实战练习场](practice/index.zh.html) | 冰淇淋店 · 月租事务所 · 学习工厂 · 录取咨询室（12 项任务，自动判定） | — |

## 语言

本系列可以用韩语原版以及 6 种外语版本阅读。

- 选择方法：点击页面最上方菜单中的 🌐 语言选择框，或右下角的 🌐 横幅即可选择。所选语言会被浏览器记住。
- 自动切换：首次进入韩语页面时，若浏览器语言为受支持的语言，会自动切换到该语言版本。若直接打开译文网址，则会照原样打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 制作方法
- 文案位于 `data/*.py`（各部分文案、共通角色·缩写·参考资料），`python3 build.py` 生成 HTML。
- 数据由 `python3 tools/gen.py assets/data.js` 生成（固定种子的教学示例）。计算由浏览器直接完成：`assets/reg.js`（最小二乘·结果表·梯度下降·岭·Lasso·树·提升·神经网络·逻辑·泊松·分位数·Shapley 值）。
- 检查：`python3 tools/verify_numbers.py`（与 statsmodels·scikit-learn 对照），`python3 tools/check.py`（390·1280px，控制台错误），`python3 tools/test_practice.py`（练习场任务判定）。
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- 知识索引·请求包原始文件：`kg/` 文件夹。人物性格检查：`docs/PERSONA_REVIEW.md`。

## 参考资料
The Architecture Series「Types of Regression Models」，DataInterview「Regression Models」「Linear Regression」，MLTut「Regression Models」，@mathemetica「Logistic & Softmax Regression」，「Regression Algorithms in Machine Learning」，eeanimation「Least-Squares Estimation」「Spearman Rank Correlation」「Multiple Regression Assumption #1 Linearity」，Joshua Salami Peter「PCA」，Insightforge「OLS」，Matt Lee「今日的数学直觉」，James 等 (2013) 等。

所有数字均由为本系列专门制作的教学示例数据计算得出。

文 · 安尚善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo 公司 CEO

---

<a id="ja"></a>

# 回帰予測・分析大会 — 一本の直線から回帰の家族まで

行列・ベクトルを初めて学ぶ方のための回帰解説シリーズです。**ショウジョウバエチーム**(インターン1 シア · X1 · X2)と**アバボットチーム**(インターン2 モア · 助手 ハル · X3)が6ラウンドの回帰大会を戦い、**博士**が審判を務めます。すべてのラウンドに共通して流れる考えは一つ、**はずれ(残差)を最も小さく、そして正直に測ること**です。

| ページ | 内容 | ラウンドの結果 |
|---|---|---|
| [目次](index.ja.html) | 二つのチーム、大会のルール、全体像、記号辞典、原データから直したところ | — |
| [パート1 直線を一本引く](part1_line.ja.html) | 第1〜4章: 回帰とは、ピアソン・スピアマンの相関、最小二乗、R²・RMSE | アバボット勝ち (最小二乗19個 : 二点結び27個) |
| [パート2 手がかり複数と結果表](part2_table.ja.html) | 第5〜9章: 重回帰、ŷ = Xβ と影、結果表(係数・SE・t・p)、自由度調整R²・AIC、多重共線性・PCA | ショウジョウバエ勝ち (AIC選択 5.8万円 : 手がかり10個 9.6万円) |
| [パート3 残差が言うこと](part3_resid.ja.html) | 第10〜14章: 残差のグラフ、等分散・正規性・独立、対数・多項式、影響点、シンプソンのパラドックス | ショウジョウバエ勝ち (二次曲線8回 : 直線18回) |
| [パート4 自分で見つけて下る](part4_learn.ja.html) | 第15〜20章: 勾配降下、学習率、SGD、過学習、リッジ、ラッソ・エラスティックネット | アバボット勝ち (学習率0.5 : 0.03) |
| [パート5 曲線モデルと説明](part5_curve.ja.html) | 第21〜25章: 決定木、森・ブースティング、KNN・SVR・ニューラルネット、シャープレイ値、SHAP 対 回帰係数・残差 | アバボット勝ち (ブースティング0.42億 : 直線0.65億) |
| [パート6 回帰の家族](part6_family.ja.html) | 第26〜30章: ロジスティック、ソフトマックス、ポアソン、分位点、パネル・多層・時系列 | 決勝 ショウジョウバエ勝ち → **最終 3 : 3** |
| [実戦演習場](practice/index.ja.html) | アイスクリーム店 · 家賃事務所 · 学習工場 · 合格相談室 (課題12個、自動判定) | — |

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版へ移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 作り方
- 文言は `data/*.py`(パートごとの文言、共通のキャラクター・略語・参考資料)に書き、`python3 build.py` がHTMLを作ります。
- データは `python3 tools/gen.py assets/data.js`(固定の種による教育用の例)。計算はブラウザが直接行います: `assets/reg.js`(最小二乗・結果表・勾配降下・リッジ・ラッソ・木・ブースティング・ニューラルネット・ロジスティック・ポアソン・分位点・シャープレイ値)。
- 点検: `python3 tools/verify_numbers.py`(statsmodels・scikit-learnと照合)、`python3 tools/check.py`(390・1280px、コンソールエラー)、`python3 tools/test_practice.py`(演習場の課題判定)。
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- 知識索引・依頼の束の原本: `kg/` フォルダ。ペルソナ検査: `docs/PERSONA_REVIEW.md`。

## 参考資料
The Architecture Series 「Types of Regression Models」、DataInterview 「Regression Models」・「Linear Regression」、MLTut 「Regression Models」、@mathemetica 「Logistic & Softmax Regression」、「Regression Algorithms in Machine Learning」、eeanimation 「Least-Squares Estimation」、「Spearman Rank Correlation」、「Multiple Regression Assumption #1 Linearity」、Joshua Salami Peter 「PCA」、Insightforge 「OLS」、Matt Lee 「今日の数学的直観」、James ら (2013) など。

数字はすべてこのシリーズのために作った教育用の例データで計算しました。

文 · 安相善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (株)M-Robo 代表

---

<a id="uz"></a>

# Regressiya bashorat va tahlil musobaqasi — bitta toʻgʻri chiziqdan regressiya oilasigacha

Matritsa va vektorlarni yangi oʻrganayotganlar uchun regressiya izohlar seriyasi. **Pashsha jamoasi** (stajyor 1 Sia · X1 · X2) va **AbaBot jamoasi** (stajyor 2 Moa · yordamchi Haru · X3) oltita raundli regressiya musobaqasida bellashadi, **doktor** hakam. Barcha raundlarda bir xil gʻoya: **xatoni (qoldiqni) eng kichik qilish va uni halol oʻlchash**.

| bet | Mazmun | Raund natijalari |
|---|---|---|
| [Mundarija](index.uz.html) | Ikki jamoa, musobaqa qoidalari, umumiy manzara, belgilar lugʻati, asl maʼlumotda tuzatilgan joylar | — |
| [1-qism Bitta chiziq chizish](part1_line.uz.html) | 1–4-boblar: regressiya nima, Pirson va Spirmen korrelyatsiyasi, eng kichik kvadratlar, R²·RMSE | AbaBot gʻolib (eng kichik kvadratlar 19 ta : ikki nuqta bogʻlash 27 ta) |
| [2-qism Bir nechta belgi va natijalar jadvali](part2_table.uz.html) | 5–9-boblar: koʻp oʻlchovli regressiya, ŷ = Xβ va soya, natijalar jadvali (koeffitsient·SE·t·p), tuzatilgan R²·AIC, multikollinearlik·PCA | Pashsha gʻolib (AIC tanlash 5,8 ming som : 10 ta belgi 9,6 ming som) |
| [3-qism Qoldiqlar nima deydi](part3_resid.uz.html) | 10–14-boblar: qoldiq grafiklari, dispersiya·normallik·mustaqillik, log·koʻphad, taʼsirchan nuqtalar, Simpson paradoksi | Pashsha gʻolib (ikkinchi darajali egri 8 marta : toʻgʻri chiziq 18 marta) |
| [4-qism Oʻzi topib pastga tushish](part4_learn.uz.html) | 15–20-boblar: gradient tushish, oʻrganish tezligi, SGD, haddan tashqari moslashish, ridge, lasso·elastic net | AbaBot gʻolib (oʻrganish tezligi 0,5 : 0,03) |
| [5-qism Egri modellar va tushuntirish](part5_curve.uz.html) | 21–25-boblar: qaror daraxti, oʻrmon·kuchaytirish, KNN·SVR·neyron tarmoq, Shapley qiymati, SHAP va regressiya koeffitsienti·qoldiq | 주판봇 승 (부스팅 0.42억 : 직선 0.65억) |
| [6-qism Regressiya oilasi](part6_family.uz.html) | 26–30-boblar: logistik, softmax, Puasson, kvantil, panel·koʻp darajali·vaqt qatori | Final: Pashsha gʻolib → **yakuniy 3 : 3** |
| [Amaliyot maydoni](practice/index.uz.html) | Muzqaymoq doʻkoni · Ijara idorasi · Oʻquv fabrikasi · Qabul maslahat xonasi (12 ta vazifa, avtomatik hakamlik) | — |

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilidagi versiyada koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash katagi yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi kirganingizda brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi versiyaga oʻtiladi. Tarjima manzili orqali kirsangiz, shu holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Qanday yasaladi
- Matnlar `data/*.py` (qismlar matni, umumiy belgilar·qisqartmalar·manbalar), `python3 build.py` esa HTML yasaydi.
- Maʼlumot: `python3 tools/gen.py assets/data.js` (doimiy urugʻli oʻquv misoli). Hisob-kitobni brauzer oʻzi bajaradi: `assets/reg.js` (eng kichik kvadratlar, natijalar jadvali, gradient tushish, ridge, lasso, daraxt, kuchaytirish, neyron tarmoq, logistik, Puasson, kvantil, Shapley qiymati).
- Tekshiruv: `python3 tools/verify_numbers.py` (statsmodels·scikit-learn bilan solishtirish), `python3 tools/check.py` (390·1280px, konsol xatolari), `python3 tools/test_practice.py` (amaliyot vazifalari hakamligi).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Bilimlar indeksi va soʻrov manbasi: `kg/` papkasi. Persona tekshiruvi: `docs/PERSONA_REVIEW.md`.

## Manbalar
The Architecture Series «Types of Regression Models», DataInterview «Regression Models»·«Linear Regression», MLTut «Regression Models», @mathemetica «Logistic & Softmax Regression», «Regression Algorithms in Machine Learning», eeanimation «Least-Squares Estimation», «Spearman Rank Correlation», «Multiple Regression Assumption #1 Linearity», Joshua Salami Peter «PCA», Insightforge «OLS», Matt Lee «Bugungi matematik intuitsiya», James va boshqalar (2013) va boshqalar.

Barcha raqamlar bu seriya uchun yaratilgan oʻquv misol maʼlumotlari bilan hisoblangan.

Muallif: Anisulin (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari

---

<a id="ru"></a>

# Конкурс регрессий и анализа — от одной прямой до семейства регрессий

Серия объяснений регрессии для тех, кто впервые встречается с матрицами и векторами. **Команда Дрозофилы** (стажёр Сия · X1 · X2) и **команда АбаБота** (стажёр Моа · ассистент Хару · X3) проводят шесть раундов конкурса регрессий, а **Доктор** судит. Общая мысль всех раундов одна: **сделать ошибку (остатки) как можно меньше и измерять её честно**.

| стр. | Содержание | Итоги раундов |
|---|---|---|
| [Оглавление](index.ru.html) | Две команды, правила конкурса, общая картина, словарь обозначений, исправления по исходным данным | — |
| [Часть 1 Проводим одну линию](part1_line.ru.html) | Главы 1~4: что такое регрессия, корреляции Пирсона и Спирмена, МНК, R² и RMSE | Победил АбаБот (МНК 19 : соединение двух точек 27) |
| [Часть 2 Много признаков и таблица результатов](part2_table.ru.html) | Главы 5~9: множественная регрессия, ŷ = Xβ и тень, таблица результатов (коэффициенты·SE·t·p), скорректированный R²·AIC, мультиколлинеарность·PCA | Победа дрозофилы (выбор по AIC 5,8 тыс. вон : 10 признаков 9,6 тыс. вон) |
| [Часть 3 Что говорят остатки](part3_resid.ru.html) | Главы 10~14: график остатков, гомоскедастичность·нормальность·независимость, логарифм и полиномы, выбросы, парадокс Симпсона | Победила дрозофила (квадратичная кривая 8 раз : прямая 18 раз) |
| [Часть 4 Спускаемся, находя сами](part4_learn.ru.html) | Главы 15~20: спуск по градиенту, скорость обучения, SGD, переобучение, гребень, лассо·эластичная сеть | Победил АбаБот (скорость обучения 0.5 : 0.03) |
| [Часть 5 Кривые модели и объяснения](part5_curve.ru.html) | Главы 21~25: деревья решений, лес·бустинг, KNN·SVR·нейросети, значения Шепли, SHAP против коэффициентов и остатков | 주판봇 승 (부스팅 0.42억 : 직선 0.65억) |
| [Часть 6 Семейство регрессий](part6_family.ru.html) | Главы 26~30: логистическая, софтмакс, пуассон, квантили, панельная·многоуровневая·временной ряд | Финал: победила дрозофила → **итог 3 : 3** |
| [Полигон практики](practice/index.ru.html) | Магазин мороженого · агентство аренды · фабрика обучения · консультация о поступлении (12 миссий, автоматическая проверка) | — |

## Язык

Серия доступна на корейском оригинале и на шести иностранных языках.

- Как выбрать: в верхнем меню выберите язык или нажмите 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы зашли по адресу перевода, страница откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте к адресу `?lang=en` и т. п.
- Файлы языковых версий имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Как собрать
- Тексты лежат в `data/*.py` (по частям, общие персонажи·сокращения·источники), `python3 build.py` создаёт HTML.
- Данные: `python3 tools/gen.py assets/data.js` (учебные примеры с фиксированным зерном). Вычисления выполняет браузер: `assets/reg.js` (МНК·таблица результатов·спуск по градиенту·гребень·лассо·деревья·бустинг·нейросети·логистическая·пуассон·квантили·значения Шепли).
- Проверка: `python3 tools/verify_numbers.py` (сверка со statsmodels·scikit-learn), `python3 tools/check.py` (390·1280px, ошибки консоли), `python3 tools/test_practice.py` (проверка миссий полигона).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Исходники индекса знаний и пакетов запросов: папка `kg/`. Проверка персонажей: `docs/PERSONA_REVIEW.md`.

## Источники
The Architecture Series «Types of Regression Models», DataInterview «Regression Models» и «Linear Regression», MLTut «Regression Models», @mathemetica «Logistic & Softmax Regression», «Regression Algorithms in Machine Learning», eeanimation «Least-Squares Estimation», «Spearman Rank Correlation», «Multiple Regression Assumption #1 Linearity», Joshua Salami Peter «PCA», Insightforge «OLS», Matt Lee «Математическая интуиция дня», James и др. (2013) и другие.

Все числа рассчитаны по учебным данным, созданным специально для этой серии.

Автор — Ан Сансун (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo

---

<a id="vi"></a>

# Giải đấu hồi quy dự đoán·phân tích — Từ một đường thẳng đến cả gia đình hồi quy

Đây là loạt giải thích hồi quy dành cho người mới học ma trận và vectơ. **Đội Ruồi giấm** (thực tập sinh 1 Sia · X1 · X2) và **đội AbaBot** (thực tập sinh 2 Moa · trợ lý Haru · X3) thi đấu sáu vòng hồi quy, còn **Tiến sĩ** làm trọng tài. Ý tưởng xuyên suốt mọi vòng chỉ có một: **làm cho sai lệch (phần dư) nhỏ nhất, và đo đạc một cách trung thực**.

| trang | Nội dung | Kết quả các vòng |
|---|---|---|
| [Mục lục](index.vi.html) | Hai đội, luật thi đấu, bức tranh tổng thể, bảng ký hiệu, và các chỗ đã sửa theo dữ liệu gốc | — |
| [Phần 1 Kẻ một đường thẳng](part1_line.vi.html) | Chương 1~4: Hồi quy là gì, tương quan Pearson·Spearman, bình phương tối thiểu, R²·RMSE | AbaBot thắng (bình phương tối thiểu 19 : nối hai điểm 27) |
| [Phần 2 Nhiều tín hiệu và bảng kết quả](part2_table.vi.html) | Chương 5~9: Hồi quy đa biến, ŷ = Xβ và bóng, bảng kết quả (hệ số·SE·t·p), R² hiệu chỉnh·AIC, đa cộng tuyến·PCA | Победа дрозофилы (выбор по AIC 5,8 тыс. вон : 10 признаков 9,6 тыс. вон) |
| [Phần 3 Phần dư nói gì](part3_resid.vi.html) | Chương 10~14: Biểu đồ phần dư, đồng phương sai·chuẩn·độc lập, log·đa thức, điểm ảnh hưởng, nghịch lý Simpson | Ruồi giấm thắng (đường cong bậc hai 8 lần : đường thẳng 18 lần) |
| [Phần 4 Tự tìm đường xuống dốc](part4_learn.vi.html) | Chương 15~20: Hạ gradient, tốc độ học, SGD, quá khớp, ridge, lasso·elastic net | AbaBot thắng (tốc độ học 0,5 : 0,03) |
| [Phần 5 Mô hình đường cong và giải thích](part5_curve.vi.html) | Chương 21~25: Cây quyết định, rừng·boosting, KNN·SVR·mạng nơ-ron, giá trị Shapley, SHAP so với hệ số hồi quy·phần dư | 주판봇 승 (부스팅 0.42억 : 직선 0.65억) |
| [Phần 6 Gia đình hồi quy](part6_family.vi.html) | Chương 26~30: Logistic, softmax, Poisson, phân vị, bảng·đa tầng·chuỗi thời gian | Chung kết: Ruồi giấm thắng → **chung cuộc 3 : 3** |
| [Phòng thực hành](practice/index.vi.html) | Quán kem · Văn phòng cho thuê · Nhà máy học · Phòng tư vấn đỗ (12 nhiệm vụ, tự chấm điểm) | — |

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: Dùng hộp 🌐 chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trong trình duyệt.
- Tự động chuyển: Khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Cách tạo
- Văn bản nằm trong `data/*.py` (lời thoại theo phần, nhân vật chung, viết tắt, tài liệu tham khảo), và `python3 build.py` tạo ra HTML.
- Dữ liệu tạo bằng `python3 tools/gen.py assets/data.js` (ví dụ giáo dục với hạt giống cố định). Việc tính toán do trình duyệt thực hiện: `assets/reg.js` (bình phương tối thiểu·bảng kết quả·hạ gradient·ridge·lasso·cây·boosting·mạng nơ-ron·logistic·Poisson·phân vị·giá trị Shapley).
- Kiểm tra: `python3 tools/verify_numbers.py` (đối chiếu với statsmodels·scikit-learn), `python3 tools/check.py` (390·1280px, lỗi console), `python3 tools/test_practice.py` (chấm nhiệm vụ phòng thực hành).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Chỉ mục tri thức và bản gốc gói yêu cầu: thư mục `kg/`. Kiểm tra nhân vật: `docs/PERSONA_REVIEW.md`.

## Tài liệu tham khảo
The Architecture Series 「Types of Regression Models」, DataInterview 「Regression Models」·「Linear Regression」, MLTut 「Regression Models」, @mathemetica 「Logistic & Softmax Regression」, 「Regression Algorithms in Machine Learning」, eeanimation 「Least-Squares Estimation」, 「Spearman Rank Correlation」, 「Multiple Regression Assumption #1 Linearity」, Joshua Salami Peter 「PCA」, Insightforge 「OLS」, Matt Lee 「Trực giác toán học hôm nay」, James và cộng sự (2013), v.v.

Mọi con số được tính từ dữ liệu ví dụ giáo dục do chính loạt bài này tạo ra.

Nội dung · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo

---

<a id="vi"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Giải đấu hồi quy dự đoán·phân tích — Từ một đường thẳng đến cả gia đình hồi quy

Đây là loạt giải thích hồi quy dành cho người mới học ma trận và vectơ. **Đội Ruồi giấm** (thực tập sinh 1 Sia · X1 · X2) và **đội AbaBot** (thực tập sinh 2 Moa · trợ lý Haru · X3) thi đấu sáu vòng hồi quy, còn **Tiến sĩ** làm trọng tài. Ý tưởng xuyên suốt mọi vòng chỉ có một: **làm cho sai lệch (phần dư) nhỏ nhất, và đo đạc một cách trung thực**.

| trang | Nội dung | Kết quả các vòng |
|---|---|---|
| [Mục lục](index.vi.html) | Hai đội, luật thi đấu, bức tranh tổng thể, bảng ký hiệu, và các chỗ đã sửa theo dữ liệu gốc | — |
| [Phần 1 Kẻ một đường thẳng](part1_line.vi.html) | Chương 1~4: Hồi quy là gì, tương quan Pearson·Spearman, bình phương tối thiểu, R²·RMSE | AbaBot thắng (bình phương tối thiểu 19 : nối hai điểm 27) |
| [Phần 2 Nhiều tín hiệu và bảng kết quả](part2_table.vi.html) | Chương 5~9: Hồi quy đa biến, ŷ = Xβ và bóng, bảng kết quả (hệ số·SE·t·p), R² hiệu chỉnh·AIC, đa cộng tuyến·PCA | 초파리 승 (AIC 선택 5.8만 원 : 단서 10개 9.6만 원) |
| [Phần 3 Phần dư nói gì](part3_resid.vi.html) | Chương 10~14: Biểu đồ phần dư, đồng phương sai·chuẩn·độc lập, log·đa thức, điểm ảnh hưởng, nghịch lý Simpson | Ruồi giấm thắng (đường cong bậc hai 8 lần : đường thẳng 18 lần) |
| [Phần 4 Tự tìm đường xuống dốc](part4_learn.vi.html) | Chương 15~20: Hạ gradient, tốc độ học, SGD, quá khớp, ridge, lasso·elastic net | AbaBot thắng (tốc độ học 0,5 : 0,03) |
| [Phần 5 Mô hình đường cong và giải thích](part5_curve.vi.html) | Chương 21~25: Cây quyết định, rừng·boosting, KNN·SVR·mạng nơ-ron, giá trị Shapley, SHAP so với hệ số hồi quy·phần dư | 주판봇 승 (부스팅 0.42억 : 직선 0.65억) |
| [Phần 6 Gia đình hồi quy](part6_family.vi.html) | Chương 26~30: Logistic, softmax, Poisson, phân vị, bảng·đa tầng·chuỗi thời gian | Chung kết: Ruồi giấm thắng → **chung cuộc 3 : 3** |
| [Phòng thực hành](practice/index.vi.html) | Quán kem · Văn phòng cho thuê · Nhà máy học · Phòng tư vấn đỗ (12 nhiệm vụ, tự chấm điểm) | — |

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: Dùng hộp 🌐 chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trong trình duyệt.
- Tự động chuyển: Khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Cách tạo
- Văn bản nằm trong `data/*.py` (lời thoại theo phần, nhân vật chung, viết tắt, tài liệu tham khảo), và `python3 build.py` tạo ra HTML.
- Dữ liệu tạo bằng `python3 tools/gen.py assets/data.js` (ví dụ giáo dục với hạt giống cố định). Việc tính toán do trình duyệt thực hiện: `assets/reg.js` (bình phương tối thiểu·bảng kết quả·hạ gradient·ridge·lasso·cây·boosting·mạng nơ-ron·logistic·Poisson·phân vị·giá trị Shapley).
- Kiểm tra: `python3 tools/verify_numbers.py` (đối chiếu với statsmodels·scikit-learn), `python3 tools/check.py` (390·1280px, lỗi console), `python3 tools/test_practice.py` (chấm nhiệm vụ phòng thực hành).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Chỉ mục tri thức và bản gốc gói yêu cầu: thư mục `kg/`. Kiểm tra nhân vật: `docs/PERSONA_REVIEW.md`.

## Tài liệu tham khảo
The Architecture Series 「Types of Regression Models」, DataInterview 「Regression Models」·「Linear Regression」, MLTut 「Regression Models」, @mathemetica 「Logistic & Softmax Regression」, 「Regression Algorithms in Machine Learning」, eeanimation 「Least-Squares Estimation」, 「Spearman Rank Correlation」, 「Multiple Regression Assumption #1 Linearity」, Joshua Salami Peter 「PCA」, Insightforge 「OLS」, Matt Lee 「Trực giác toán học hôm nay」, James và cộng sự (2013), v.v.

Mọi con số được tính từ dữ liệu ví dụ giáo dục do chính loạt bài này tạo ra.

Nội dung · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo

---

<a id="en"></a>

# Regression prediction and analysis competition — from one line to the family of regressions

This is a regression explainer series for people learning matrices and vectors for the first time. The **Fruit Fly team** (Intern1 Sia · X1 · X2) and the **AbaBot team** (Intern2 Moa · Assistant Haru · X3) compete in six rounds of regression matches, with the **Doctor** as referee. The one idea running through every round is **make the misses (residuals) as small as possible, and measure them honestly**.

| pages | Content | Round results |
|---|---|---|
| [Contents](index.en.html) | The two teams, match rules, the big picture, a symbol guide, and corrections made to the source material | — |
| [Part 1 Drawing one line](part1_line.en.html) | Chapters 1–4: what regression is, Pearson and Spearman correlation, least squares, R² and RMSE | AbaBot wins (least squares 19 : connect-two-points 27) |
| [Part 2 Many clues and the results table](part2_table.en.html) | Chapters 5–9: multiple regression, ŷ = Xβ and its shadow, the results table (coefficient, SE, t, p), adjusted R² and AIC, multicollinearity and PCA | Fruit Fly wins (AIC selection ₩58,000 : 10 clues ₩96,000) |
| [Part 3 What residuals say](part3_resid.en.html) | Chapters 10–14: residual plots, equal variance, normality, independence, logs and polynomials, influential points, Simpson's paradox | Fruit Fly wins (quadratic curve 8 times : straight line 18 times) |
| [Part 4 Finding the way down by yourself](part4_learn.en.html) | Chapters 15–20: gradient descent, learning rate, SGD, overfitting, ridge, lasso and elastic net | AbaBot wins (learning rate 0.5 : 0.03) |
| [Part 5 Curved models and explanation](part5_curve.en.html) | Chapters 21–25: decision trees, forests and boosting, KNN, SVR and neural networks, Shapley values, SHAP vs regression coefficients and residuals | 주판봇 승 (부스팅 0.42억 : 직선 0.65억) |
| [Part 6 The regression family](part6_family.en.html) | Chapters 26–30: logistic, softmax, Poisson, quantile, panel, multilevel, time series | Final: Fruit Fly wins → **overall 3 : 3** |
| [Practice lab](practice/index.en.html) | Ice cream shop · Rental office · Learning factory · Pass counseling room (12 missions, automatically judged) | — |

## Language

This series is available in the original Korean and six translated editions.

- How to choose: use the 🌐 language selector at the top of the menu, or the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is a supported language, it moves you to that language edition. If you enter through a translated address, it opens as is.
- Add `?lang=en` or similar to the end of the URL to open that language directly.
- Translated files are named in the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | View |
|---|---|---|
| 한국어 | `index.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## How it is built
- The text is in `data/*.py` (per-part text, shared characters, abbreviations, and references). `python3 build.py` generates the HTML.
- Data is generated by `python3 tools/gen.py assets/data.js` (educational examples with a fixed seed). Calculations are done directly in the browser: `assets/reg.js` (least squares, results table, gradient descent, ridge, lasso, trees, boosting, neural networks, logistic, Poisson, quantile, Shapley values).
- Checks: `python3 tools/verify_numbers.py` (compares with statsmodels and scikit-learn), `python3 tools/check.py` (390 and 1280 px, console errors), `python3 tools/test_practice.py` (practice lab mission judging).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Knowledge index and bundle sources: the `kg/` folder. Persona review: `docs/PERSONA_REVIEW.md`.

## References
The Architecture Series "Types of Regression Models", DataInterview "Regression Models" and "Linear Regression", MLTut "Regression Models", @mathemetica "Logistic & Softmax Regression", "Regression Algorithms in Machine Learning", eeanimation "Least-Squares Estimation" and "Spearman Rank Correlation", "Multiple Regression Assumption #1 Linearity", Joshua Salami Peter "PCA", Insightforge "OLS", Matt Lee "Today's Mathematical Intuition", James et al. (2013), and others.

All numbers were calculated from educational example data created for this series.

Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc.

---

<a id="zh"></a>

# 回归预测·分析大赛 — 从一条直线到回归家族

这是一套为初学矩阵与向量的读者准备的回归解说系列。**果蝇队**（实习生1 西娅 · X1 · X2）与**算盘宝队**（实习生2 茉雅 · 助手 Haru · X3）进行六轮回归比赛，**博士**担任裁判。所有回合共通的想法只有一个：**把误差（残差）降到最小，并诚实地衡量它**。

| 页 | 内容 | 各轮结果 |
|---|---|---|
| [目录](index.zh.html) | 两队、比赛规则、整体概览、符号词典，以及原始资料中已修正之处 | — |
| [第 1 部分 画一条线](part1_line.zh.html) | 第 1~4 章：什么是回归、皮尔逊与斯皮尔曼相关、最小二乘、R²·RMSE | 算盘宝胜（最小二乘 19 个：两点连线 27 个） |
| [第 2 部分 多个线索与结果表](part2_table.zh.html) | 第 5~9 章：多元回归、ŷ = Xβ 与影子、结果表（系数·SE·t·p）、调整 R²·AIC、多重共线性·PCA | 果蝇胜（AIC 选择 5.8 万元：10 个线索 9.6 万元） |
| [第 3 部分 残差在说什么](part3_resid.zh.html) | 第 10~14 章：残差图、等方差·正态性·独立性、对数·多项式、影响点、辛普森悖论 | 果蝇胜（二次曲线 8 次：直线 18 次） |
| [第 4 部分 自己找下坡](part4_learn.zh.html) | 第 15~20 章：梯度下降、学习率、SGD、过拟合、岭回归、Lasso·弹性网 | 算盘宝胜（学习率 0.5：0.03） |
| [第 5 部分 曲线模型与解释](part5_curve.zh.html) | 第 21~25 章：决策树、森林·提升、KNN·SVR·神经网络、Shapley 值、SHAP 对回归系数·残差 | 算盘宝胜（提升 0.42 亿：直线 0.65 亿） |
| [第 6 部分 回归家族](part6_family.zh.html) | 第 26~30 章：逻辑回归、softmax、泊松、分位数、面板·多层·时间序列 | 决赛 果蝇胜 → **最终 3 : 3** |
| [实战练习场](practice/index.zh.html) | 冰淇淋店 · 月租事务所 · 学习工厂 · 录取咨询室（12 项任务，自动判定） | — |

## 语言

本系列可以用韩语原版以及 6 种外语版本阅读。

- 选择方法：点击页面最上方菜单中的 🌐 语言选择框，或右下角的 🌐 横幅即可选择。所选语言会被浏览器记住。
- 自动切换：首次进入韩语页面时，若浏览器语言为受支持的语言，会自动切换到该语言版本。若直接打开译文网址，则会照原样打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 制作方法
- 文案位于 `data/*.py`（各部分文案、共通角色·缩写·参考资料），`python3 build.py` 生成 HTML。
- 数据由 `python3 tools/gen.py assets/data.js` 生成（固定种子的教学示例）。计算由浏览器直接完成：`assets/reg.js`（最小二乘·结果表·梯度下降·岭·Lasso·树·提升·神经网络·逻辑·泊松·分位数·Shapley 值）。
- 检查：`python3 tools/verify_numbers.py`（与 statsmodels·scikit-learn 对照），`python3 tools/check.py`（390·1280px，控制台错误），`python3 tools/test_practice.py`（练习场任务判定）。
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- 知识索引·请求包原始文件：`kg/` 文件夹。人物性格检查：`docs/PERSONA_REVIEW.md`。

## 参考资料
The Architecture Series「Types of Regression Models」，DataInterview「Regression Models」「Linear Regression」，MLTut「Regression Models」，@mathemetica「Logistic & Softmax Regression」，「Regression Algorithms in Machine Learning」，eeanimation「Least-Squares Estimation」「Spearman Rank Correlation」「Multiple Regression Assumption #1 Linearity」，Joshua Salami Peter「PCA」，Insightforge「OLS」，Matt Lee「今日的数学直觉」，James 等 (2013) 等。

所有数字均由为本系列专门制作的教学示例数据计算得出。

文 · 安尚善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo 公司 CEO

---

<a id="ja"></a>

# 回帰予測・分析大会 — 一本の直線から回帰の家族まで

行列・ベクトルを初めて学ぶ方のための回帰解説シリーズです。**ショウジョウバエチーム**(インターン1 シア · X1 · X2)と**アバボットチーム**(インターン2 モア · 助手 ハル · X3)が6ラウンドの回帰大会を戦い、**博士**が審判を務めます。すべてのラウンドに共通して流れる考えは一つ、**はずれ(残差)を最も小さく、そして正直に測ること**です。

| ページ | 内容 | ラウンドの結果 |
|---|---|---|
| [目次](index.ja.html) | 二つのチーム、大会のルール、全体像、記号辞典、原データから直したところ | — |
| [パート1 直線を一本引く](part1_line.ja.html) | 第1〜4章: 回帰とは、ピアソン・スピアマンの相関、最小二乗、R²・RMSE | アバボット勝ち (最小二乗19個 : 二点結び27個) |
| [パート2 手がかり複数と結果表](part2_table.ja.html) | 第5〜9章: 重回帰、ŷ = Xβ と影、結果表(係数・SE・t・p)、自由度調整R²・AIC、多重共線性・PCA | ショウジョウバエ勝ち (AIC選択 5.8万円 : 手がかり10個 9.6万円) |
| [パート3 残差が言うこと](part3_resid.ja.html) | 第10〜14章: 残差のグラフ、等分散・正規性・独立、対数・多項式、影響点、シンプソンのパラドックス | ショウジョウバエ勝ち (二次曲線8回 : 直線18回) |
| [パート4 自分で見つけて下る](part4_learn.ja.html) | 第15〜20章: 勾配降下、学習率、SGD、過学習、リッジ、ラッソ・エラスティックネット | アバボット勝ち (学習率0.5 : 0.03) |
| [パート5 曲線モデルと説明](part5_curve.ja.html) | 第21〜25章: 決定木、森・ブースティング、KNN・SVR・ニューラルネット、シャープレイ値、SHAP 対 回帰係数・残差 | アバボット勝ち (ブースティング0.42億 : 直線0.65億) |
| [パート6 回帰の家族](part6_family.ja.html) | 第26〜30章: ロジスティック、ソフトマックス、ポアソン、分位点、パネル・多層・時系列 | 決勝 ショウジョウバエ勝ち → **最終 3 : 3** |
| [実戦演習場](practice/index.ja.html) | アイスクリーム店 · 家賃事務所 · 学習工場 · 合格相談室 (課題12個、自動判定) | — |

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版へ移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## 作り方
- 文言は `data/*.py`(パートごとの文言、共通のキャラクター・略語・参考資料)に書き、`python3 build.py` がHTMLを作ります。
- データは `python3 tools/gen.py assets/data.js`(固定の種による教育用の例)。計算はブラウザが直接行います: `assets/reg.js`(最小二乗・結果表・勾配降下・リッジ・ラッソ・木・ブースティング・ニューラルネット・ロジスティック・ポアソン・分位点・シャープレイ値)。
- 点検: `python3 tools/verify_numbers.py`(statsmodels・scikit-learnと照合)、`python3 tools/check.py`(390・1280px、コンソールエラー)、`python3 tools/test_practice.py`(演習場の課題判定)。
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- 知識索引・依頼の束の原本: `kg/` フォルダ。ペルソナ検査: `docs/PERSONA_REVIEW.md`。

## 参考資料
The Architecture Series 「Types of Regression Models」、DataInterview 「Regression Models」・「Linear Regression」、MLTut 「Regression Models」、@mathemetica 「Logistic & Softmax Regression」、「Regression Algorithms in Machine Learning」、eeanimation 「Least-Squares Estimation」、「Spearman Rank Correlation」、「Multiple Regression Assumption #1 Linearity」、Joshua Salami Peter 「PCA」、Insightforge 「OLS」、Matt Lee 「今日の数学的直観」、James ら (2013) など。

数字はすべてこのシリーズのために作った教育用の例データで計算しました。

文 · 安相善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (株)M-Robo 代表

---

<a id="uz"></a>

# Regressiya bashorat va tahlil musobaqasi — bitta toʻgʻri chiziqdan regressiya oilasigacha

Matritsa va vektorlarni yangi oʻrganayotganlar uchun regressiya izohlar seriyasi. **Pashsha jamoasi** (stajyor 1 Sia · X1 · X2) va **AbaBot jamoasi** (stajyor 2 Moa · yordamchi Haru · X3) oltita raundli regressiya musobaqasida bellashadi, **doktor** hakam. Barcha raundlarda bir xil gʻoya: **xatoni (qoldiqni) eng kichik qilish va uni halol oʻlchash**.

| bet | Mazmun | Raund natijalari |
|---|---|---|
| [Mundarija](index.uz.html) | Ikki jamoa, musobaqa qoidalari, umumiy manzara, belgilar lugʻati, asl maʼlumotda tuzatilgan joylar | — |
| [1-qism Bitta chiziq chizish](part1_line.uz.html) | 1–4-boblar: regressiya nima, Pirson va Spirmen korrelyatsiyasi, eng kichik kvadratlar, R²·RMSE | AbaBot gʻolib (eng kichik kvadratlar 19 ta : ikki nuqta bogʻlash 27 ta) |
| [2-qism Bir nechta belgi va natijalar jadvali](part2_table.uz.html) | 5–9-boblar: koʻp oʻlchovli regressiya, ŷ = Xβ va soya, natijalar jadvali (koeffitsient·SE·t·p), tuzatilgan R²·AIC, multikollinearlik·PCA | Pashsha gʻolib (AIC tanlash 5,8 ming som : 10 ta belgi 9,6 ming som) |
| [3-qism Qoldiqlar nima deydi](part3_resid.uz.html) | 10–14-boblar: qoldiq grafiklari, dispersiya·normallik·mustaqillik, log·koʻphad, taʼsirchan nuqtalar, Simpson paradoksi | Pashsha gʻolib (ikkinchi darajali egri 8 marta : toʻgʻri chiziq 18 marta) |
| [4-qism Oʻzi topib pastga tushish](part4_learn.uz.html) | 15–20-boblar: gradient tushish, oʻrganish tezligi, SGD, haddan tashqari moslashish, ridge, lasso·elastic net | AbaBot gʻolib (oʻrganish tezligi 0,5 : 0,03) |
| [5-qism Egri modellar va tushuntirish](part5_curve.uz.html) | 21–25-boblar: qaror daraxti, oʻrmon·kuchaytirish, KNN·SVR·neyron tarmoq, Shapley qiymati, SHAP va regressiya koeffitsienti·qoldiq | 주판봇 승 (부스팅 0.42억 : 직선 0.65억) |
| [6-qism Regressiya oilasi](part6_family.uz.html) | 26–30-boblar: logistik, softmax, Puasson, kvantil, panel·koʻp darajali·vaqt qatori | Final: Pashsha gʻolib → **yakuniy 3 : 3** |
| [Amaliyot maydoni](practice/index.uz.html) | Muzqaymoq doʻkoni · Ijara idorasi · Oʻquv fabrikasi · Qabul maslahat xonasi (12 ta vazifa, avtomatik hakamlik) | — |

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilidagi versiyada koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash katagi yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi kirganingizda brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi versiyaga oʻtiladi. Tarjima manzili orqali kirsangiz, shu holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Qanday yasaladi
- Matnlar `data/*.py` (qismlar matni, umumiy belgilar·qisqartmalar·manbalar), `python3 build.py` esa HTML yasaydi.
- Maʼlumot: `python3 tools/gen.py assets/data.js` (doimiy urugʻli oʻquv misoli). Hisob-kitobni brauzer oʻzi bajaradi: `assets/reg.js` (eng kichik kvadratlar, natijalar jadvali, gradient tushish, ridge, lasso, daraxt, kuchaytirish, neyron tarmoq, logistik, Puasson, kvantil, Shapley qiymati).
- Tekshiruv: `python3 tools/verify_numbers.py` (statsmodels·scikit-learn bilan solishtirish), `python3 tools/check.py` (390·1280px, konsol xatolari), `python3 tools/test_practice.py` (amaliyot vazifalari hakamligi).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Bilimlar indeksi va soʻrov manbasi: `kg/` papkasi. Persona tekshiruvi: `docs/PERSONA_REVIEW.md`.

## Manbalar
The Architecture Series «Types of Regression Models», DataInterview «Regression Models»·«Linear Regression», MLTut «Regression Models», @mathemetica «Logistic & Softmax Regression», «Regression Algorithms in Machine Learning», eeanimation «Least-Squares Estimation», «Spearman Rank Correlation», «Multiple Regression Assumption #1 Linearity», Joshua Salami Peter «PCA», Insightforge «OLS», Matt Lee «Bugungi matematik intuitsiya», James va boshqalar (2013) va boshqalar.

Barcha raqamlar bu seriya uchun yaratilgan oʻquv misol maʼlumotlari bilan hisoblangan.

Muallif: Anisulin (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari

---

<a id="ru"></a>

# Конкурс регрессий и анализа — от одной прямой до семейства регрессий

Серия объяснений регрессии для тех, кто впервые встречается с матрицами и векторами. **Команда Дрозофилы** (стажёр Сия · X1 · X2) и **команда АбаБота** (стажёр Моа · ассистент Хару · X3) проводят шесть раундов конкурса регрессий, а **Доктор** судит. Общая мысль всех раундов одна: **сделать ошибку (остатки) как можно меньше и измерять её честно**.

| стр. | Содержание | Итоги раундов |
|---|---|---|
| [Оглавление](index.ru.html) | Две команды, правила конкурса, общая картина, словарь обозначений, исправления по исходным данным | — |
| [Часть 1 Проводим одну линию](part1_line.ru.html) | Главы 1~4: что такое регрессия, корреляции Пирсона и Спирмена, МНК, R² и RMSE | Победил АбаБот (МНК 19 : соединение двух точек 27) |
| [Часть 2 Много признаков и таблица результатов](part2_table.ru.html) | Главы 5~9: множественная регрессия, ŷ = Xβ и тень, таблица результатов (коэффициенты·SE·t·p), скорректированный R²·AIC, мультиколлинеарность·PCA | Победа дрозофилы (выбор по AIC 5,8 тыс. вон : 10 признаков 9,6 тыс. вон) |
| [Часть 3 Что говорят остатки](part3_resid.ru.html) | Главы 10~14: график остатков, гомоскедастичность·нормальность·независимость, логарифм и полиномы, выбросы, парадокс Симпсона | Победила дрозофила (квадратичная кривая 8 раз : прямая 18 раз) |
| [Часть 4 Спускаемся, находя сами](part4_learn.ru.html) | Главы 15~20: спуск по градиенту, скорость обучения, SGD, переобучение, гребень, лассо·эластичная сеть | Победил АбаБот (скорость обучения 0.5 : 0.03) |
| [Часть 5 Кривые модели и объяснения](part5_curve.ru.html) | Главы 21~25: деревья решений, лес·бустинг, KNN·SVR·нейросети, значения Шепли, SHAP против коэффициентов и остатков | 주판봇 승 (부스팅 0.42억 : 직선 0.65억) |
| [Часть 6 Семейство регрессий](part6_family.ru.html) | Главы 26~30: логистическая, софтмакс, пуассон, квантили, панельная·многоуровневая·временной ряд | Финал: победила дрозофила → **итог 3 : 3** |
| [Полигон практики](practice/index.ru.html) | Магазин мороженого · агентство аренды · фабрика обучения · консультация о поступлении (12 миссий, автоматическая проверка) | — |

## Язык

Серия доступна на корейском оригинале и на шести иностранных языках.

- Как выбрать: в верхнем меню выберите язык или нажмите 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы зашли по адресу перевода, страница откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте к адресу `?lang=en` и т. п.
- Файлы языковых версий имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Как собрать
- Тексты лежат в `data/*.py` (по частям, общие персонажи·сокращения·источники), `python3 build.py` создаёт HTML.
- Данные: `python3 tools/gen.py assets/data.js` (учебные примеры с фиксированным зерном). Вычисления выполняет браузер: `assets/reg.js` (МНК·таблица результатов·спуск по градиенту·гребень·лассо·деревья·бустинг·нейросети·логистическая·пуассон·квантили·значения Шепли).
- Проверка: `python3 tools/verify_numbers.py` (сверка со statsmodels·scikit-learn), `python3 tools/check.py` (390·1280px, ошибки консоли), `python3 tools/test_practice.py` (проверка миссий полигона).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Исходники индекса знаний и пакетов запросов: папка `kg/`. Проверка персонажей: `docs/PERSONA_REVIEW.md`.

## Источники
The Architecture Series «Types of Regression Models», DataInterview «Regression Models» и «Linear Regression», MLTut «Regression Models», @mathemetica «Logistic & Softmax Regression», «Regression Algorithms in Machine Learning», eeanimation «Least-Squares Estimation», «Spearman Rank Correlation», «Multiple Regression Assumption #1 Linearity», Joshua Salami Peter «PCA», Insightforge «OLS», Matt Lee «Математическая интуиция дня», James и др. (2013) и другие.

Все числа рассчитаны по учебным данным, созданным специально для этой серии.

Автор — Ан Сансун (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo

---

<a id="vi"></a>

# Giải đấu hồi quy dự đoán·phân tích — Từ một đường thẳng đến cả gia đình hồi quy

Đây là loạt giải thích hồi quy dành cho người mới học ma trận và vectơ. **Đội Ruồi giấm** (thực tập sinh 1 Sia · X1 · X2) và **đội AbaBot** (thực tập sinh 2 Moa · trợ lý Haru · X3) thi đấu sáu vòng hồi quy, còn **Tiến sĩ** làm trọng tài. Ý tưởng xuyên suốt mọi vòng chỉ có một: **làm cho sai lệch (phần dư) nhỏ nhất, và đo đạc một cách trung thực**.

| trang | Nội dung | Kết quả các vòng |
|---|---|---|
| [Mục lục](index.vi.html) | Hai đội, luật thi đấu, bức tranh tổng thể, bảng ký hiệu, và các chỗ đã sửa theo dữ liệu gốc | — |
| [Phần 1 Kẻ một đường thẳng](part1_line.vi.html) | Chương 1~4: Hồi quy là gì, tương quan Pearson·Spearman, bình phương tối thiểu, R²·RMSE | AbaBot thắng (bình phương tối thiểu 19 : nối hai điểm 27) |
| [Phần 2 Nhiều tín hiệu và bảng kết quả](part2_table.vi.html) | Chương 5~9: Hồi quy đa biến, ŷ = Xβ và bóng, bảng kết quả (hệ số·SE·t·p), R² hiệu chỉnh·AIC, đa cộng tuyến·PCA | 초파리 승 (AIC 선택 5.8만 원 : 단서 10개 9.6만 원) |
| [Phần 3 Phần dư nói gì](part3_resid.vi.html) | Chương 10~14: Biểu đồ phần dư, đồng phương sai·chuẩn·độc lập, log·đa thức, điểm ảnh hưởng, nghịch lý Simpson | Ruồi giấm thắng (đường cong bậc hai 8 lần : đường thẳng 18 lần) |
| [Phần 4 Tự tìm đường xuống dốc](part4_learn.vi.html) | Chương 15~20: Hạ gradient, tốc độ học, SGD, quá khớp, ridge, lasso·elastic net | AbaBot thắng (tốc độ học 0,5 : 0,03) |
| [Phần 5 Mô hình đường cong và giải thích](part5_curve.vi.html) | Chương 21~25: Cây quyết định, rừng·boosting, KNN·SVR·mạng nơ-ron, giá trị Shapley, SHAP so với hệ số hồi quy·phần dư | 주판봇 승 (부스팅 0.42억 : 직선 0.65억) |
| [Phần 6 Gia đình hồi quy](part6_family.vi.html) | Chương 26~30: Logistic, softmax, Poisson, phân vị, bảng·đa tầng·chuỗi thời gian | Chung kết: Ruồi giấm thắng → **chung cuộc 3 : 3** |
| [Phòng thực hành](practice/index.vi.html) | Quán kem · Văn phòng cho thuê · Nhà máy học · Phòng tư vấn đỗ (12 nhiệm vụ, tự chấm điểm) | — |

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: Dùng hộp 🌐 chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trong trình duyệt.
- Tự động chuyển: Khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/Regression_model_lab_01/index.vi.html) |
<!-- /i18n:langtable -->

## Cách tạo
- Văn bản nằm trong `data/*.py` (lời thoại theo phần, nhân vật chung, viết tắt, tài liệu tham khảo), và `python3 build.py` tạo ra HTML.
- Dữ liệu tạo bằng `python3 tools/gen.py assets/data.js` (ví dụ giáo dục với hạt giống cố định). Việc tính toán do trình duyệt thực hiện: `assets/reg.js` (bình phương tối thiểu·bảng kết quả·hạ gradient·ridge·lasso·cây·boosting·mạng nơ-ron·logistic·Poisson·phân vị·giá trị Shapley).
- Kiểm tra: `python3 tools/verify_numbers.py` (đối chiếu với statsmodels·scikit-learn), `python3 tools/check.py` (390·1280px, lỗi console), `python3 tools/test_practice.py` (chấm nhiệm vụ phòng thực hành).
- 표지: Genspark 정식 픽셀아트(지시문 `docs/IMG_PROMPTS.md`, 요청 꾸러미 `docs/genspark_request/`). 받은 그림은 `python3 tools/import_covers.py <폴더>`로 반영합니다. `tools/make_covers.py`는 예전 임시 표지 생성기입니다.
- Chỉ mục tri thức và bản gốc gói yêu cầu: thư mục `kg/`. Kiểm tra nhân vật: `docs/PERSONA_REVIEW.md`.

## Tài liệu tham khảo
The Architecture Series 「Types of Regression Models」, DataInterview 「Regression Models」·「Linear Regression」, MLTut 「Regression Models」, @mathemetica 「Logistic & Softmax Regression」, 「Regression Algorithms in Machine Learning」, eeanimation 「Least-Squares Estimation」, 「Spearman Rank Correlation」, 「Multiple Regression Assumption #1 Linearity」, Joshua Salami Peter 「PCA」, Insightforge 「OLS」, Matt Lee 「Trực giác toán học hôm nay」, James và cộng sự (2013), v.v.

Mọi con số được tính từ dữ liệu ví dụ giáo dục do chính loạt bài này tạo ra.

Nội dung · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo
