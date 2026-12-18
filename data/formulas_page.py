# formulas_page.py — 공식 한 장 (회귀 공식 9개를 한 쪽에 모은 복습 카드)
CARDS = [
 # (번호, 이름, 한 줄 뜻, 식(이 시리즈 기호), 숫자로 한 번, [(링크, 이름)])
 ('1', '선형회귀 — 직선 하나로 맞히기',
  '단서 x 하나로 값 y를 맞히는 직선이에요. β₀은 출발 높이(절편), β₁은 x가 1 늘 때 y가 느는 양(기울기)입니다.',
  'ŷ = β₀ + β₁x',
  'ŷ = 10 + 15x 에서 공부 2시간이면 ŷ = 10 + 15 × 2 = <b>40점</b>',
  [('part1_line.html#ch1', '챕터 1'), ('part1_line.html#ch3', '챕터 3')]),
 ('2', '손실 MSE — 얼마나 빗나갔나를 한 숫자로',
  '빗나감(잔차)을 제곱해서 평균 낸 값이에요. 이 숫자를 가장 작게 만드는 계수를 찾는 것이 회귀의 목표입니다.',
  'MSE = (1/n) Σ(yᵢ − ŷᵢ)²',
  '잔차 −5, +10, −5 → (25 + 100 + 25) ÷ 3 = <b>50</b>',
  [('part1_line.html#ch3', '챕터 3'), ('part4_learn.html#ch15', '챕터 15')]),
 ('3', '경사 하강 — 조금씩 내려가며 찾기',
  '손실이 줄어드는 쪽으로 계수를 조금씩 옮깁니다. 한 번에 옮기는 크기를 정하는 숫자가 학습률 η예요.',
  'β ← β − η × (손실의 기울기) &nbsp;=&nbsp; β − η × (2/n) Xᵀ(Xβ − y)',
  'β = 1, 기울기 = 6, η = 0.05 → 1 − 0.05 × 6 = <b>0.7</b>',
  [('part4_learn.html#ch15', '챕터 15'), ('part4_learn.html#ch16', '챕터 16')]),
 ('4', '정규방정식 — 반복 없이 한 번에',
  '손실이 가장 낮은 자리를 공식 하나로 바로 계산합니다. 단서끼리 겹쳐서 (XᵀX)의 역행렬이 없으면 쓸 수 없어요.',
  'β = (XᵀX)⁻¹ Xᵀy',
  '점 (1, 20), (2, 50), (3, 50): XᵀX = [[3, 6], [6, 14]], Xᵀy = [120, 270] → β = (<b>10, 15</b>). 챕터 3에서 구한 직선과 같아요',
  [('part2_table.html#ch6', '챕터 6'), ('part2_table.html#ch9', '챕터 9')]),
 ('5', '규제 — 릿지와 라쏘',
  '계수가 커지면 벌점을 더해 과적합을 막습니다. 릿지는 계수를 작게 줄이고, 라쏘는 쓸모없는 단서의 계수를 0으로 만들어요.',
  '릿지: β = (XᵀX + λI)⁻¹ Xᵀy &nbsp; · &nbsp; 라쏘: 손실 + λ Σ|βⱼ|',
  '단서 하나, Σxy = 30, Σx² = 2 일 때 β = 30 ÷ (2 + λ): λ = 0 → <b>15</b>, λ = 1 → <b>10</b>, λ = 4 → <b>5</b>',
  [('part4_learn.html#ch19', '챕터 19'), ('part4_learn.html#ch20', '챕터 20')]),
 ('6', '평가 점수 — MAE, RMSE, R²',
  'MAE는 빗나감 크기의 평균, RMSE는 크게 빗나간 것을 더 무겁게 센 평균, R²는 평균으로만 찍었을 때보다 빗나감을 얼마나 줄였나예요.',
  'MAE = Σ|yᵢ − ŷᵢ| ÷ n &nbsp; · &nbsp; RMSE = √(Σ(yᵢ − ŷᵢ)² ÷ n) &nbsp; · &nbsp; R² = 1 − SSE ÷ SST',
  '잔차 −5, +10, −5, SST = 600 → MAE ≈ <b>6.7</b>, RMSE ≈ <b>7.1</b>, R² = 1 − 150 ÷ 600 = <b>0.75</b>',
  [('part1_line.html#ch4', '챕터 4')]),
 ('7', '다중회귀 — 단서가 여러 개',
  '단서마다 계수를 하나씩 붙여 더합니다. 단서가 둘이면 직선이 평면이 돼요. 숫자 표 X와 계수 묶음 β의 곱 Xβ로 짧게 씁니다.',
  'ŷ = β₀ + β₁x₁ + β₂x₂ + … + βₚxₚ = Xβ',
  'β = (2, 3, −1), 단서 x₁ = 4, x₂ = 5 → 2 + 3 × 4 − 1 × 5 = <b>9</b>',
  [('part2_table.html#ch5', '챕터 5'), ('part2_table.html#ch6', '챕터 6')]),
 ('8', '다항회귀 — 휘는 관계',
  'x², x³ 같은 단서를 새로 만들어 곡선을 맞춥니다. 계수 β에 대해서는 여전히 더하기뿐이라 최소제곱을 그대로 써요. 차수를 너무 올리면 과적합이 생깁니다.',
  'ŷ = β₀ + β₁x + β₂x² + … + β<sub>d</sub>x<sup>d</sup>',
  'β = (1, 2, −0.5), x = 2 → 1 + 2 × 2 − 0.5 × 4 = <b>3</b>',
  [('part3_resid.html#ch12', '챕터 12'), ('part4_learn.html#ch18', '챕터 18')]),
 ('9', '로지스틱 회귀 — 확률 맞히기',
  '직선 점수 z를 S자 함수 σ에 넣어 0~1 사이의 확률로 바꿉니다. 합격·불합격처럼 둘 중 하나를 맞힐 때 써요.',
  'P(y = 1) = σ(z) = 1 ÷ (1 + e<sup>−z</sup>), &nbsp; z = β₀ + β₁x',
  'z = 0 → 1 ÷ (1 + 1) = <b>0.5</b>, &nbsp; z = 2 → 1 ÷ (1 + 0.135) ≈ <b>0.88</b>',
  [('part6_family.html#ch26', '챕터 26')]),
]

SYMBOLS = [
 ('w (가중치 묶음)', 'β (계수 묶음)', '같은 것. 이 시리즈는 통계 쪽 이름 β를 씁니다'),
 ('w₀, b', 'β₀', '절편. 로지스틱 칸만 b로 따로 떼어 쓴 것뿐, 같은 것이에요'),
 ('α (학습률)', 'η (에타)', '이 시리즈에서 α는 엘라스틱넷의 섞는 비율(챕터 20)이라 학습률은 η로 씁니다'),
 ('‖w‖₂²', 'Σ βⱼ²', '계수 제곱의 합 (릿지 벌점)'),
 ('‖w‖₁', 'Σ |βⱼ|', '계수 크기(절댓값)의 합 (라쏘 벌점)'),
 ('φ(x)', '[1, x, x², …, x<sup>d</sup>]', 'x 하나로 만든 새 단서 묶음 (다항 단서)'),
 ('X (n × p), y (n × 1)', 'X, y', 'n은 데이터 개수(줄), p는 단서 개수(칸)'),
]


def build(g):
    spr, dialog, nav, head, footer = [g[k] for k in ['spr', 'dialog', 'nav', 'head', 'footer']]
    P = dict(slug='formulas', file='formulas.html', num='공식 한 장',
             title='공식 한 장 — 회귀 공식 9개를 한눈에',
             desc='회귀 예측·분석 대회의 복습 카드. 선형회귀, MSE, 경사 하강, 정규방정식, 릿지·라쏘, MAE·RMSE·R², 다중회귀, 다항회귀, 로지스틱 회귀 공식을 작은 숫자 예시와 챕터 링크로 한 쪽에 모았습니다.',
             og='assets/img/og_index.webp')
    h = head(P) + nav('formulas.html')
    h += f'''<header class="hero" id="top"><div class="wrap"><div class="kicker">회귀 예측·분석 대회 · 복습 카드</div><h1>공식 한 장</h1>
<p class="sub">여섯 라운드에서 나온 회귀 공식 가운데 가장 자주 쓰는 9개를 한 쪽에 모았어요. 공식마다 <b>말로 한 줄</b>, <b>작은 숫자로 한 번</b>, 그리고 <b>자세히 배운 챕터</b>로 가는 길을 붙였습니다.</p>
<div style="margin-top:24px">{dialog([('doc','smile','대회가 끝나면 심판이 나눠 주는 규칙표예요. 처음부터 외울 필요는 없어요. 챕터를 읽다가 공식이 헷갈릴 때 돌아와서 확인하면 됩니다.'),('haru','smile','다른 자료의 공식표와 기호가 조금씩 달라요. 아래 "기호 맞춰 읽기" 표를 같이 보면 덜 헷갈려요.')])}</div></div></header>'''
    cards = ''
    for n, t, m, eq, tr, links in CARDS:
        ln = ' · '.join(f'<a href="{a}">{b}</a>' for a, b in links)
        cards += (f'<div class="fcard" id="f{n}"><div class="fnum">{n}</div><h3>{t}</h3><p>{m}</p>'
                  f'<div class="eqn">{eq}</div><div class="try"><b>숫자로 한 번</b> — {tr}</div>'
                  f'<p class="note">자세히: {ln}</p></div>')
    h += f'<section class="sec" id="cards"><div class="wrap stack"><h2>공식 9개</h2><div class="fgrid">{cards}</div></div></section>'
    rows = ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in SYMBOLS)
    h += f'''<section class="sec" id="symbols"><div class="wrap stack"><h2>기호 맞춰 읽기 — 다른 공식표와 이 시리즈</h2>
<p>머신러닝 공식표는 흔히 계수를 w(weight, 가중치)로, 통계 교과서는 β(베타)로 씁니다. 이름만 다르고 뜻은 같아요. 이 시리즈는 β를 씁니다.</p>
<div class="tbl"><table><tr><th>다른 공식표의 기호</th><th>이 시리즈의 기호</th><th>뜻과 주의할 점</th></tr>{rows}</table></div>
<p class="note">기호를 처음부터 하나씩 읽는 법은 <a href="index.html#how">목차의 기호 사전</a>에 있어요.</p></div></section>'''
    h += '''<section class="sec" id="check"><div class="wrap stack"><h2>공식표를 볼 때 확인할 것</h2>
<div class="aicheck"><div class="h">🤖 AI 판단 코너 — 이 공식표, 그대로 믿어도 될까?</div>
<p>주판봇이 인터넷에서 「Regression Formulas for AI」(MLTUT) 공식표를 가져왔어요. 공식 9개 모두 큰 틀은 맞습니다. 다만 아래 다섯 곳은 알고 읽어야 해요.</p>
<ol><li><b>경사 하강 식의 2</b> — 공식표는 β ← β − α(1/n)Xᵀ(Xβ − y)로 적었어요. MSE를 미분하면 기울기는 <b>(2/n)</b>Xᵀ(Xβ − y)입니다. 빠진 2는 학습률 안에 들어갔다고 보면 틀린 식은 아니에요. 다만 같은 학습률 숫자를 넣어도 걸음 크기가 2배 차이 나니, 학습률을 옮겨 쓸 때 조심하세요.</li>
<li><b>α가 두 가지 뜻</b> — 공식표의 α는 학습률이에요. 이 시리즈 챕터 20에서는 α가 엘라스틱넷의 섞는 비율이라, 학습률은 η로 씁니다.</li>
<li><b>라쏘 식의 1/n</b> — 공식표는 (1/n)Σ(…)² + λΣ|β|, 이 시리즈와 scikit-learn은 Σ(…)² ÷ 2n + λΣ|β|를 써요. 모양은 같고 λ 숫자의 크기만 달라집니다. 프로그램마다 λ를 그대로 옮기면 안 되는 이유예요.</li>
<li><b>R²가 음수?</b> — 공식표 말대로 R²는 음수가 될 수 있어요. 훈련 데이터의 최소제곱 직선에서는 0~1이지만, <b>처음 보는 데이터</b>에서 평균으로만 찍은 것보다 더 빗나가면 0보다 작아집니다.</li>
<li><b>정규방정식의 조건</b> — "XᵀX의 역행렬이 있을 때"라는 조건이 중요해요. 단서끼리 겹치면(챕터 9) 역행렬이 없거나 아주 불안정해지고, 그때 λI를 더한 릿지(5번)가 해결책이 됩니다.</li></ol></div>
<div class="tbl"><table><tr><th>질문</th><th>이렇게 확인</th></tr>
<tr><td>평가 점수는 어느 데이터로 쟀나?</td><td>훈련 데이터로 잰 R²·RMSE는 자기 숙제를 자기가 채점한 점수예요. 처음 보는 데이터의 점수를 보세요 (<a href="part1_line.html#ch4">챕터 4</a>, <a href="part4_learn.html#ch18">챕터 18</a>).</td></tr>
<tr><td>경사 하강과 정규방정식, 답이 다르면?</td><td>같은 손실을 줄이므로 충분히 내려가면 같은 답이 나와야 해요. 다르면 학습률이 너무 작거나 반복이 모자란 거예요 (<a href="part4_learn.html#ch16">챕터 16</a>).</td></tr>
<tr><td>MAE와 RMSE가 많이 다르면?</td><td>크게 빗나간 점이 몇 개 있다는 신호예요. 잔차 그림에서 그 점을 찾아보세요 (<a href="part3_resid.html#ch13">챕터 13</a>).</td></tr></table></div></div></section>'''
    q = [
        dict(id='fq1', q='빗나감이 0, 0, 15인 모델의 MAE와 RMSE는?', opts=['5와 5', '5와 약 8.7', '15와 15'], ans=1,
             ok='MAE = 15 ÷ 3 = 5, RMSE = √(225 ÷ 3) = √75 ≈ 8.7이에요. 크게 빗나간 한 번을 RMSE가 더 무겁게 셉니다.',
             no='MAE는 크기의 평균, RMSE는 제곱의 평균에 루트예요. 각각 한 번씩 계산해 보세요.'),
        dict(id='fq2', q='다른 공식표의 w := w − α∇L 에서 α는 이 시리즈의 어떤 기호일까요?', opts=['λ (벌점 크기)', 'η (학습률)', 'β (계수)'], ans=1,
             ok='맞아요. 이 시리즈에서 α는 엘라스틱넷의 섞는 비율이라, 학습률은 η로 씁니다.',
             no='w := w − (어떤 숫자) × 기울기에서, 그 숫자는 한 번에 얼마나 옮길지를 정해요.'),
        dict(id='fq3', q='정규방정식 β = (XᵀX)⁻¹Xᵀy를 쓸 수 없는 경우는?', opts=['데이터가 100개보다 많을 때', '단서끼리 완전히 겹쳐 XᵀX의 역행렬이 없을 때', '단서가 2개일 때'], ans=1,
             ok='맞아요. 그때는 λI를 더한 릿지가 역행렬을 만들어 줍니다.',
             no='공식 안의 (·)⁻¹, 즉 "표의 나눗셈"이 언제 안 되는지 떠올려 보세요 (챕터 9).'),
    ]
    from html import escape as E
    h += '<section class="sec" id="quiz"><div class="wrap stack"><h2>확인 퀴즈 — 3문항</h2>'
    for x in q:
        h += (f'<div class="quiz" id="{x["id"]}" data-ans="{x["ans"]}" data-ok="{E(x["ok"])}" data-no="{E(x["no"])}"><div class="q">{x["q"]}</div><div class="opts">'
              + ''.join(f'<button type="button">{o}</button>' for o in x['opts']) + '</div><div class="fb" aria-live="polite"></div></div>')
    h += '</div></section>'
    h += '''<section class="sec" id="source"><div class="wrap stack"><h2>참고한 자료</h2>
<p>MLTUT, 「Regression Formulas for AI」 인포그래픽 (www.mltut.com). 공식은 이 시리즈의 기호로 다시 쓰고, 숫자 예시와 설명은 이 시리즈의 챕터에서 가져왔어요. 그림은 옮기지 않았습니다.</p></div></section>'''
    P['nextprev'] = '<div class="nextprev"><a href="index.html">← 목차</a><a href="practice/index.html">실전 연습장 →</a></div>'
    h += footer(P) + '</body></html>'
    open('formulas.html', 'w').write(h)
    print('formulas.html')
