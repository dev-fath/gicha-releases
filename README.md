# 집중열차 - Focus Train

고속철도 실제 시간표로 집중 시간을 정하는 안드로이드 앱의 소개 · 개인정보처리방침 · 스토어 등록 자료를 두는 곳입니다. 앱 코드는 비공개 저장소에 있고, 설치는 Google Play 로만 합니다(곧 출시).

- 소개: https://dev-fath.github.io/gicha-releases/ ([English](https://dev-fath.github.io/gicha-releases/en/))
- 개인정보처리방침: https://dev-fath.github.io/gicha-releases/privacy.html ([English](https://dev-fath.github.io/gicha-releases/en/privacy.html))
- 문의: fath.dev.777@gmail.com

목적지를 고르면 그 열차가 실제로 걸리는 시간만큼 집중합니다. 서울에서 부산까지 2시간 38분. 회원가입 · 광고 · 분석 도구 · 운영 서버가 없고, 승차 기록은 기기에만 저장됩니다.

## 저장소 구성

| 경로 | 내용 |
| --- | --- |
| `docs/` | GitHub Pages — 소개(`index.html`) · 처리방침(`privacy.html`), 영문은 `docs/en/` |
| `docs/DECISIONS.md` | 추천안으로 정한 것 — 오너 확인 목록 |
| `store/listing.md` | Play 등록정보(제목 · 짧은 · 자세한 설명 ko/en, 카테고리) |
| `store/content-rating.md` · `store/data-safety.md` | 콘텐츠 등급 · 데이터 보안 양식 답 초안 |
| `store/release-notes.md` | 출시 노트 초안 |
| `store/graphics/` | 확정 아이콘(`icon.png`, A4) · 그래픽 이미지 2안 · 첫 후보 기록 |
| `store/check_lengths.py` | Play 글자 수 한도 확인 — `python3 store/check_lengths.py` |
