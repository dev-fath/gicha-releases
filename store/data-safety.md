# 데이터 보안 양식 답 초안

Play Console › 정책 › 앱 콘텐츠 › 데이터 보안. 근거: dev-fath/gicha 코드(2026-12-09, t5 반영). 출시 빌드의 **병합된** 매니페스트 권한은 `POST_NOTIFICATIONS` · `USE_EXACT_ALARM` · `SCHEDULE_EXACT_ALARM`(`maxSdkVersion=32`) · `RECEIVE_BOOT_COMPLETED` · `com.android.vending.BILLING` · `VIBRATE` · `INTERNET` · `ACCESS_NETWORK_STATE`(+ 앱 내부용 `DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION`). `INTERNET` · `ACCESS_NETWORK_STATE` 는 Play 결제 라이브러리(의존하는 `com.google.android.datatransport`)가, `VIBRATE` 는 `flutter_local_notifications` 가 넣는다. `WAKE_LOCK` 은 없다(화면 꺼짐 방지는 창 플래그). 의존성은 `shared_preferences` · `flutter_local_notifications` · `timezone` · `in_app_purchase` · `audioplayers` · `wakelock_plus` · `package_info_plus` · `url_launcher`(분석 · 광고 · 크래시 SDK 없음).

## 개요 질문

| 질문 | 답 |
| --- | --- |
| 앱이 필수 사용자 데이터 유형을 수집하거나 공유하나요? | **아니요** |

「아니요」 를 고르면 나머지 질문(암호화 · 삭제 요청 등)은 나오지 않는다.

## 왜 「수집 없음」 인가

- Play 정의의 「수집」 은 **기기 밖으로 전송**하는 것이다. 승차 기록 · 설정 · 구매 여부는 `shared_preferences` 로 기기 안에만 저장하고 전송하지 않는다 → 수집 아님.
- 결제: 결제 정보 · 구매 내역은 Google Play 결제 시스템이 처리한다. 앱은 기기의 Play 스토어 앱에서 구매 상태를 받아 기기 안에서만 쓰고, 개발자 서버로 보내지 않는다(서버 없음) → 앱의 수집으로 적지 않는다.
  Google 안내: 결제 서비스가 사용자에게서 직접 받고 앱이 그 정보에 접근하지 않는 결제 데이터는 신고하지 않아도 된다 — [데이터 보안 섹션 도움말](https://support.google.com/googleplay/android-developer/answer/10787469) 의 결제 서비스 FAQ, [앱의 데이터 사용 신고](https://developer.android.com/privacy-and-security/declare-data-use).
- 결제 라이브러리의 `INTERNET` · `ACCESS_NETWORK_STATE`: 앱 코드가 쓰는 권한이 아니다. 라이브러리가 결제 확인을 위해 Google 과 통신한다. 라이브러리가 따로 진단 기록을 Google 로 보내는지는 공식 문서에서 확인하지 못했다 — Play Console 양식을 채울 때 Play 결제 라이브러리 안내가 바뀌었는지 한 번 더 본다.
- 설정의 링크(개인정보처리방침 · 데이터 출처)는 `url_launcher` 로 기기 브라우저를 연다. 앱이 보내는 데이터는 없다.
- 도착 알림은 기기 안 예약 알림(`flutter_local_notifications`, 정확 알람이 막히면 앱의 `AlarmManager.setWindow`)이고, 푸시 토큰 · FCM 을 쓰지 않는다. 정확한 알람 권한(`USE_EXACT_ALARM` · `SCHEDULE_EXACT_ALARM`)은 시각 예약일 뿐 데이터를 모으거나 보내지 않는다 — 데이터 보안 양식과 상관없고, 앱 콘텐츠의 「정확한 알람」 신고는 따로 한다(dev-fath/gicha `docs/DECISIONS.md` 58).
- 시간표는 빌드 때 앱 안 데이터 파일로 넣는다. 앱이 TAGO · GTFS 서버를 부르지 않고, API 키도 앱에 없다(`tool/kr/build_kr.py` 주석).

## 다시 볼 때 — 이 중 하나라도 생기면 「수집 있음」 으로 바뀔 수 있다

- Firebase Analytics · Crashlytics 같은 분석 · 크래시 SDK 추가 → 「앱 활동」 · 「앱 정보 및 성능」 · 「기기 ID」 수집
- 서버 영수증 검증(구매 토큰을 개발자 서버로 전송) 추가 → 「구매 내역」 수집
- 시간표 · 풍경을 앱 실행 중 내려받기 → 전송되는 값(IP 등)을 다시 판단
- 의존성을 바꾸면 병합된 매니페스트(`build/app/intermediates/merged_manifests/release/…/AndroidManifest.xml`)의 권한을 다시 본다 — 위 목록과 달라지면 이 문서 · 처리방침을 고친다
