# ETF 5년 수익 추계 · 실시간 시세 앱

월 650만원 일반계좌 ETF 포트폴리오(QQQM · SPLG · SCHD · KODEX 200)의 5년 수익 추계와
**야후 파이낸스 실시간 시세**를 모바일·PC 어디서나 확인하는 웹앱입니다.

GitHub Pages로 무료 배포하면 휴대폰·컴퓨터 어디서든 같은 주소로 접속해 똑같은 화면을 볼 수 있습니다.

---

## 📁 파일 구성

```
etf-app/
├── index.html                      ← 앱 본체 (이 파일이 화면)
├── prices.json                     ← 시세 캐시 (자동 갱신됨)
├── README.md                       ← 이 안내문
├── scripts/
│   └── fetch_prices.py             ← 야후 시세 수집 스크립트
└── .github/
    └── workflows/
        └── update-prices.yml       ← 30분마다 시세 자동 갱신
```

모든 파일을 **폴더 구조 그대로** GitHub에 올려야 합니다.

---

## 🚀 GitHub 배포 — 10분 따라하기

컴퓨터에 별도 프로그램 설치 없이, GitHub 홈페이지 화면만으로 끝납니다.

### 1단계 — GitHub 가입·로그인

1. https://github.com 접속 → 계정이 없으면 **Sign up**으로 무료 가입
2. 로그인합니다.

### 2단계 — 새 저장소(Repository) 만들기

1. 오른쪽 위 **`+`** → **New repository** 클릭
2. **Repository name**: `etf-app` (원하는 영문 이름, 띄어쓰기 없이)
3. **Public** 선택 (GitHub Pages 무료 배포에 필요)
4. 아래 **Add a README file**은 **체크하지 않음** (그대로 비워둠)
5. **Create repository** 클릭

### 3단계 — 파일 업로드

1. 만들어진 저장소 화면에서 **uploading an existing file** 링크 클릭
   (또는 **Add file ▾ → Upload files**)
2. 받은 파일들을 **폴더째 끌어다 놓기**:
   - `index.html`, `prices.json`, `README.md`
   - `scripts` 폴더, `.github` 폴더 — **폴더 그대로** 끌어 놓으면 안의 파일도 함께 올라갑니다
3. 아래 **Commit changes** 버튼 클릭

> ⚠️ `.github/workflows/update-prices.yml` 이 함께 올라갔는지 꼭 확인하세요.
> 폴더 업로드가 안 되면, **Add file ▾ → Create new file** 에서
> 파일 이름 칸에 `.github/workflows/update-prices.yml` 을 그대로 입력하면
> 폴더가 자동으로 만들어집니다. (`scripts/fetch_prices.py` 도 같은 방법으로)

### 4단계 — GitHub Pages 켜기 (웹사이트 주소 생성)

1. 저장소 상단 **Settings** → 왼쪽 메뉴 **Pages**
2. **Source**: `Deploy from a branch`
3. **Branch**: `main` 선택, 폴더는 `/ (root)` → **Save**
4. 1~2분 뒤 새로고침하면 다음 형태의 주소가 나옵니다:

   ```
   https://(내아이디).github.io/etf-app/
   ```

   이 주소가 바로 앱 주소입니다. **PC·휴대폰 어디서나 이 주소로 접속**하면 됩니다.

### 5단계 — 자동 시세 갱신 권한 켜기 (중요)

30분마다 시세를 자동 저장하려면 작업 권한이 필요합니다.

1. **Settings → Actions → General**
2. 맨 아래 **Workflow permissions**
3. **Read and write permissions** 선택 → **Save**
4. **Settings → Actions → General** 위쪽에서 Actions가 **Allow** 상태인지 확인

설정 후, **Actions** 탭 → `ETF 시세 자동 갱신` → **Run workflow** 로 한 번 직접 돌려보면
`prices.json` 이 최신 시세로 바뀌는 것을 확인할 수 있습니다.

---

## 📱 모바일·PC 동시 사용

배포가 끝나면 **한 개의 주소**로 두 기기 모두 사용합니다.

- **PC**: 브라우저 즐겨찾기에 주소 추가
- **휴대폰**:
  - 아이폰(Safari) — 공유 버튼 → **홈 화면에 추가**
  - 안드로이드(Chrome) — 메뉴(⋮) → **홈 화면에 추가**
  - 추가하면 일반 앱처럼 아이콘으로 실행됩니다.

화면은 기기 크기에 맞춰 자동으로 조정됩니다(반응형). 데이터(시세·계산)는
같은 파일을 읽으므로 PC와 휴대폰이 항상 동일하게 보입니다.

---

## 📡 실시간 시세는 이렇게 동작합니다 (하이브리드)

| 순서 | 방식 | 설명 |
|------|------|------|
| 1순위 | **접속 시 실시간 조회** | 페이지를 열 때 야후 파이낸스에서 직접 현재가를 가져옵니다. |
| 2순위 | **자동 저장 캐시** | 실시간 조회가 막히면 30분마다 저장된 `prices.json` 을 사용합니다. |

- 실시간 조회는 브라우저 보안(CORS) 때문에 공개 중계 서버를 거칩니다. 가끔 느리거나 실패할 수 있습니다.
- 그래서 GitHub Actions가 **30분마다** 시세를 받아 `prices.json` 에 저장해 둡니다 → 항상 최신에 가까운 값이 보장됩니다.
- 화면 상단의 점 색으로 상태를 알 수 있습니다:
  - 🟢 초록 = 실시간 조회 성공
  - 🟡 노랑 = 자동 저장 캐시 사용 중
  - 🔴 빨강 = 조회 실패 (새로고침 버튼으로 재시도)

조회 대상 티커: `QQQM` · `SPLG` · `SCHD` · `069500.KS`(KODEX 200) · `KRW=X`(원/달러 환율)

---

## 🔧 자주 묻는 질문

**Q. 시세가 "자동 저장 캐시"로만 표시돼요.**
중계 서버가 일시적으로 막힌 상태입니다. `prices.json` 이 30분마다 갱신되므로
값 자체는 최신에 가깝습니다. 잠시 후 새로고침하면 실시간으로 바뀝니다.

**Q. Actions가 prices.json을 안 바꿔요.**
5단계의 **Read and write permissions** 설정을 확인하세요. 또한 미국장 마감 시간대에는
가격 변동이 없어 커밋이 생략될 수 있습니다(정상).

**Q. 시세를 더 자주 갱신하고 싶어요.**
`.github/workflows/update-prices.yml` 의 `cron: "*/30 * * * *"` 에서
`30` 을 `15` 등으로 바꾸세요. (단, GitHub 무료 한도와 야후 차단 위험을 고려해 15분 이상 권장)

**Q. 종목을 추가·변경하고 싶어요.**
`scripts/fetch_prices.py` 의 `SYMBOLS` 와 `index.html` 의 `SYMBOLS`·`META` 를 함께 수정하면 됩니다.

---

## ⚠️ 안내

이 앱의 5년 수익 추계는 **가정 수익률에 따른 추정치**이며, 실시간 시세는 거래소·환율에 따라
**15~20분 지연**될 수 있습니다. 세금 계산은 일반적인 기준에 따른 참고용으로, 실제 세액은
개인별 상황에 따라 달라집니다. 투자 및 세무 판단은 전문가와 상담하시기 바랍니다.

시세 출처: Yahoo Finance.
