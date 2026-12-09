# 데이터 보안 양식 답 초안

Play Console › 정책 › 앱 콘텐츠 › 데이터 보안. 근거: dev-fath/gicha 작업 중 코드(2026-12-09) — `android/app/src/main/AndroidManifest.xml` 권한은 `POST_NOTIFICATIONS` · `RECEIVE_BOOT_COMPLETED` · `com.android.vending.BILLING` 셋, 의존성은 `shared_preferences` · `flutter_local_notifications` · `timezone` · `in_app_purchase` · `audioplayers`(분석 · 광고 · 크래시 SDK 없음).

## 개요 질문

| 질문 | 답 |
| --- | --- |
| 앱이 필수 사용자 데이터 유형을 수집하거나 공유하나요? | **아니요** |

「아니요」 를 고르면 나머지 질문(암호화 · 삭제 요청 등)은 나오지 않는다.

## 왜 「수집 없음」 인가

- Play 정의의 「수집」 은 **기기 밖으로 전송**하는 것이다. 승차 기록 · 설정 · 구매 여부는 `shared_preferences` 로 기기 안에만 저장하고 전송하지 않는다 → 수집 아님.
- 결제: 결제 정보 · 구매 내역은 Google Play 결제 시스템이 처리한다. 앱은 기기의 Play 스토어 앱에서 구매 상태를 받아 기기 안에서만 쓰고, 개발자 서버로 보내지 않는다(서버 없음) → 앱의 수집으로 적지 않는다.
- 도착 알림은 기기 안 예약 알림(`flutter_local_notifications`)이고, 푸시 토큰 · FCM 을 쓰지 않는다.
- 시간표는 빌드 때 앱 안 데이터 파일로 넣는다. 앱이 TAGO · GTFS 서버를 부르지 않고, API 키도 앱에 없다(`tool/kr/build_kr.py` 주석).

## 다시 볼 때 — 이 중 하나라도 생기면 「수집 있음」 으로 바뀔 수 있다

- Firebase Analytics · Crashlytics 같은 분석 · 크래시 SDK 추가 → 「앱 활동」 · 「앱 정보 및 성능」 · 「기기 ID」 수집
- 서버 영수증 검증(구매 토큰을 개발자 서버로 전송) 추가 → 「구매 내역」 수집
- 시간표 · 풍경을 앱 실행 중 내려받기 → 전송되는 값(IP 등)을 다시 판단
- 출시 빌드의 병합된 매니페스트에 위 셋 말고 권한이 더 붙었는지(예: 라이브러리가 넣는 `INTERNET` · `ACCESS_NETWORK_STATE` · `WAKE_LOCK`) 출시 전에 한 번 확인한다
