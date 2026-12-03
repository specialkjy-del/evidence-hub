#!/usr/bin/env python3
"""PubMed에서 부위별 새 논문(가이드라인, 체계적 문헌고찰, 메타분석, RCT)을 모아 data/papers.json에 추가합니다.

- 표준 라이브러리만 사용합니다 (설치할 패키지 없음).
- AI 요약은 하지 않습니다. 제목·저자·저널·연도·논문 유형·링크만 가져오고,
  요약(summary)은 비워 두어 사람이 원문을 읽고 작성하도록 합니다.

환경 변수 (선택)
  DAYS           최근 며칠 동안 PubMed에 등록된 논문을 찾을지 (기본 8)
  MAX_PER_REGION 부위별 최대 몇 편까지 가져올지 (기본 15)
  NCBI_API_KEY   NCBI API 키 (있으면 요청 한도가 늘어남)
  NCBI_EMAIL     NCBI에 알릴 연락 이메일
"""
import json
import os
import sys
import time
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"

DAYS = int(os.environ.get("DAYS", "8"))
MAX_PER_REGION = int(os.environ.get("MAX_PER_REGION", "15"))
API_KEY = os.environ.get("NCBI_API_KEY", "").strip()
EMAIL = os.environ.get("NCBI_EMAIL", "").strip()

PT_FILTER = (
    '("physical therapy"[tiab] OR physiotherapy[tiab] OR exercise[tiab] '
    'OR rehabilitation[tiab] OR "manual therapy"[tiab] OR "Exercise Therapy"[mh] '
    'OR "Physical Therapy Modalities"[mh])'
)
TYPE_FILTER = (
    '("Practice Guideline"[pt] OR "Guideline"[pt] OR "Systematic Review"[pt] '
    'OR "Meta-Analysis"[pt] OR "Randomized Controlled Trial"[pt])'
)
KEEP_TYPES = {
    "Practice Guideline",
    "Guideline",
    "Systematic Review",
    "Meta-Analysis",
    "Randomized Controlled Trial",
    "Review",
}


def call(endpoint, params):
    params = dict(params)
    params["tool"] = "evidence-hub"
    if EMAIL:
        params["email"] = EMAIL
    if API_KEY:
        params["api_key"] = API_KEY
    url = BASE + endpoint + "?" + urllib.parse.urlencode(params)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception as exc:  # 네트워크 오류는 두 번 더 시도
            if attempt == 2:
                raise
            print(f"  재시도 ({exc})", file=sys.stderr)
            time.sleep(2 + attempt * 2)
        finally:
            time.sleep(0.12 if API_KEY else 0.4)


def search(region_query):
    term = f"({region_query}) AND {PT_FILTER} AND {TYPE_FILTER}"
    res = call(
        "esearch.fcgi",
        {
            "db": "pubmed",
            "term": term,
            "retmode": "json",
            "retmax": MAX_PER_REGION,
            "sort": "pub_date",
            "datetype": "edat",
            "reldate": DAYS,
        },
    )
    return res.get("esearchresult", {}).get("idlist", [])


def summaries(pmids):
    if not pmids:
        return {}
    res = call("esummary.fcgi", {"db": "pubmed", "id": ",".join(pmids), "retmode": "json"})
    result = res.get("result", {})
    return {pid: result[pid] for pid in result.get("uids", [])}


def to_record(pid, s, region_id):
    authors = [a.get("name", "") for a in s.get("authors", []) if a.get("authtype") == "Author"]
    if len(authors) > 3:
        author_str = f"{authors[0]}, et al."
    else:
        author_str = ", ".join(authors)
    year = (s.get("pubdate") or s.get("epubdate") or "")[:4]
    doi = ""
    for aid in s.get("articleids", []):
        if aid.get("idtype") == "doi":
            doi = aid.get("value", "")
    types = [t for t in s.get("pubtype", []) if t in KEEP_TYPES] or s.get("pubtype", [])
    return {
        "pmid": pid,
        "region": region_id,
        "title": s.get("title", "").strip(),
        "authors": author_str,
        "journal": s.get("source", ""),
        "year": int(year) if year.isdigit() else None,
        "types": types,
        "doi": doi,
        "url": f"https://pubmed.ncbi.nlm.nih.gov/{pid}/",
        "added": date.today().isoformat(),
        "summary": None,
    }


def main():
    regions = json.loads((DATA / "regions.json").read_text(encoding="utf-8"))
    papers_path = DATA / "papers.json"
    papers = json.loads(papers_path.read_text(encoding="utf-8"))
    known = {p["pmid"] for p in papers if p.get("pmid")}

    added = 0
    for region in regions:
        if not region.get("query"):
            continue
        print(f"[{region['name']}] 검색 중...")
        ids = [pid for pid in search(region["query"]) if pid not in known]
        if not ids:
            print("  새 논문 없음")
            continue
        for pid, s in summaries(ids).items():
            if pid in known:
                continue
            papers.append(to_record(pid, s, region["id"]))
            known.add(pid)
            added += 1
            print(f"  + {pid} {s.get('title', '')[:70]}")

    papers.sort(key=lambda p: (p.get("added", ""), p.get("year") or 0), reverse=True)
    papers_path.write_text(json.dumps(papers, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    meta_path = DATA / "meta.json"
    meta = {"lastUpdate": date.today().isoformat(), "lastAdded": added}
    meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"완료: 새 논문 {added}편 추가")


if __name__ == "__main__":
    main()
