# 부위별 근거 허브

근골격계 물리치료 **임상진료지침(가이드라인)** 과 **새 논문**을 신체 부위별(목, 어깨, 허리, 고관절, 무릎, 발목·발)로 정리하는 웹사이트입니다.

- 코딩 없이 GitHub 웹 화면에서 파일만 고쳐 운영할 수 있습니다.
- **매주 월요일 아침**, GitHub가 PubMed에서 부위별 새 가이드라인·체계적 문헌고찰·메타분석·RCT를 자동으로 모아 옵니다.
- 자동으로 모으는 것은 **제목·저자·저널·연도·링크뿐**입니다. 요약은 AI가 지어내지 않도록 사람이 원문을 읽고 작성합니다. 요약이 없는 논문은 사이트에 ‘요약 대기’로 표시됩니다.

---

## 1. 폴더 구성

| 파일 | 역할 |
|---|---|
| `index.html` | 사이트 화면 (고칠 필요 없음) |
| `data/config.json` | 사이트 이름, 운영 기관, 문의처, 안내 문구 |
| `data/regions.json` | 부위 목록과 부위별 PubMed 검색식 |
| `data/guidelines.json` | 가이드라인 요약 (사람이 작성) |
| `data/papers.json` | 논문 목록 (자동 추가 + 사람이 요약 작성) |
| `data/meta.json` | 자동 수집 마지막 실행 날짜 (자동) |
| `scripts/fetch_pubmed.py` | PubMed 자동 수집 프로그램 |
| `.github/workflows/update-papers.yml` | 매주 자동 수집 예약 |

## 2. GitHub에 올리기 (처음 한 번)

1. github.com에 로그인 → 오른쪽 위 **+** → **New repository**
2. 이름 예: `evidence-hub`, **Public** 선택 → **Create repository**
3. 새 저장소 화면에서 **uploading an existing file** 클릭
4. 압축을 푼 폴더 안의 **모든 파일과 폴더**를 끌어다 놓고 **Commit changes**
   - `.github` 폴더는 숨김 폴더라 안 보일 수 있습니다. 안 올라갔다면 아래 4번을 참고해 직접 만드세요.

## 3. 사이트 공개하기

**방법 A. GitHub Pages (가장 간단)**
1. 저장소 **Settings → Pages**
2. Source: **Deploy from a branch**, Branch: **main** / **(root)** → **Save**
3. 1~2분 뒤 `https://<아이디>.github.io/evidence-hub/` 주소로 열립니다.

**방법 B. Netlify (통합돌봄 플랫폼과 같은 방식)**
1. Netlify → **Add new site → Import an existing project → GitHub** → 이 저장소 선택
2. Build command는 비우고, Publish directory는 `/` 그대로 → **Deploy**
3. 사이트 이름을 바꾸면 `○○○.netlify.app` 주소가 됩니다. 이후 GitHub에서 파일을 고칠 때마다 자동으로 다시 배포됩니다.

## 4. 매주 자동 수집 켜기

1. 저장소 **Settings → Actions → General → Workflow permissions** → **Read and write permissions** 선택 → **Save**
2. **Actions** 탭 → 왼쪽 **매주 새 논문 모으기** → **Run workflow**로 한 번 시험 실행
3. 끝나면 `data/papers.json`에 새 논문이 추가된 것을 확인합니다. 이후로는 매주 월요일 오전 8시 37분(한국 시간)에 자동 실행됩니다.

`.github/workflows/update-papers.yml`이 올라가지 않았다면: 저장소에서 **Add file → Create new file**을 누르고 파일 이름 칸에 `.github/workflows/update-papers.yml`을 입력한 뒤, 이 압축 파일 안의 같은 파일 내용을 붙여 넣고 저장하세요.

(선택) NCBI API 키가 있으면 **Settings → Secrets and variables → Actions → New repository secret**에 `NCBI_API_KEY`, 연락 이메일은 `NCBI_EMAIL`로 넣으세요. 없어도 작동합니다.

## 5. 논문 요약 쓰기

GitHub에서 `data/papers.json`을 열고 연필(✏️) 아이콘으로 편집합니다. 자동으로 들어온 논문은 `"summary": null`로 되어 있습니다. 원문을 읽고 아래처럼 바꿔 넣으세요.

```json
"summary": {
  "question": "연구 질문 (PICO를 한 문장으로)",
  "design": "대상·방법 (예: RCT 10편, 550명 메타분석)",
  "findings": "주요 결과 (수치 포함)",
  "level": "근거 수준 (예: 메타분석, 근거 확실성 낮음~중간)",
  "clinical": "임상 적용 한 줄",
  "reviewer": "검토자 이름"
}
```

- 쉼표(,)와 따옴표(")가 하나라도 빠지면 사이트가 비어 보입니다. 저장 전에 jsonlint.com 같은 곳에 붙여 넣어 확인하면 안전합니다.
- 부위가 잘못 분류된 논문은 `"region"` 값을 바꾸면 됩니다 (`neck`, `shoulder`, `lowback`, `hip`, `knee`, `ankle`, `general`).
- AI로 초안을 만들었다면, 수치와 결론을 반드시 원문과 대조한 뒤 넣으세요.
- 초록 문단이나 그림을 그대로 붙여 넣지 말고, 자기 말로 요약하세요.

## 6. 가이드라인 추가하기

`data/guidelines.json`에 아래 형식으로 하나씩 추가합니다. 처음에는 목 통증 지침 2개가 예시로 들어 있습니다.

```json
{
  "id": "고유한-영문-이름",
  "region": "knee",
  "title": "지침 제목",
  "org": "발행 기관",
  "year": 2025,
  "citation": "저자. 저널. 연도;권(호):쪽",
  "url": "https://doi.org/...",
  "groups": [
    { "name": "환자 분류", "recs": [ { "grade": "B", "text": "권고 내용" } ] }
  ],
  "clinical": "임상 적용 한 줄",
  "reviewer": "검토자",
  "reviewed": "2026-12-03"
}
```

## 6-1. 확장 기능용 자료 파일

| 파일 | 화면 | 쓰는 법 |
|---|---|---|
| `data/series.json` | 카드뉴스 연재 탭 | 카드뉴스를 만들 때마다 번호(`no`), 제목, 부위, 요약, 근거(`refs`: PMID나 가이드라인 id)를 추가. 인스타에 게시하면 `url`에 게시물 주소 입력 |
| `data/factchecks.json` | 팩트체크 탭 | 흔한 주장(`claim`), 판정(`verdict`: 맞음 / 부분적으로 맞음 / 근거 부족 / 틀림), 설명, 환자용 설명(`patient`), 근거(`refs`) |
| `data/courses.json` | 교육 과정 탭 | 협회·학회 교육 과정. `regions`에 관련 부위를 넣으면 그 부위를 볼 때 함께 표시 |

- 논문 요약과 가이드라인에 `"patient": "쉬운 설명"`을 넣으면 화면 위 **환자용** 버튼을 눌렀을 때 그 설명이 나옵니다.
- 논문 요약에 `"certainty": "낮음~중간"`을 넣으면 확실성 배지가 붙습니다.
- 논문에 `"featured": true`를 넣으면 맨 위 **이번 주 추천 논문**에 나옵니다. 한 편에만 넣으세요.
- `reviewer`에 실제 이름을 넣으면 **검토자** 탭에 기여 기록이 쌓입니다.
- 각 카드의 **링크 복사**로 그 카드만 가리키는 주소를 만들 수 있습니다. 카드뉴스 캡션에 붙이면 됩니다.

## 7. 부위나 검색식 바꾸기

`data/regions.json`에서 부위를 추가하거나 검색식(`query`)을 고칩니다. 검색식은 PubMed 검색창 문법과 같습니다. 자동 수집은 여기에 물리치료·운동·재활 관련어와 논문 유형(가이드라인, 체계적 문헌고찰, 메타분석, RCT) 조건을 붙여서 검색합니다.

## 8. 내 컴퓨터에서 미리 보기

`index.html`을 더블클릭하면 자료를 못 불러옵니다(브라우저 보안 때문). 폴더에서 아래 명령을 실행한 뒤 `http://localhost:8000`을 여세요.

```
python -m http.server 8000
```

---

이 사이트는 물리치료사와 학생을 위한 교육용 근거 요약이며, 개인의 진단이나 치료를 대신하지 않습니다.
