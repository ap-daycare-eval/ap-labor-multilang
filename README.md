# 소규모 사업장 노무 + 다국어

직원 1~30명 사장님을 위한 **노무 계산·서류 도우미**입니다. 외국인 직원이 이해할 수 있도록 베트남어, 따갈로그어, 우즈베크어, 인도네시아어, 네팔어, 태국어, 영어 번역본도 함께 만듭니다. 평소 말투로 요청하면 Claude가 알아서 이 스킬을 사용합니다.

## 할 수 있는 일
1. **임금 계산(식 공개)**: 최저임금, 주휴수당, 연장·야간·휴일 가산, 연차, 퇴직금.
2. **근로계약서 초안**: 표준근로계약서 항목 기준.
3. **급여명세서 초안**: 임금 구성과 계산 방법 포함.
4. **다국어 버전**: 한국어 원문과 번역을 나란히 보여 줍니다.

## 지키는 원칙
- 노무 대리·분쟁 판단은 하지 않고 공인노무사·고용노동부(1350) 상담을 권합니다.
- 법정 기준보다 불리한 조건 설계는 거절하고, 5인 미만 예외를 구분합니다. 번역본의 법적 기준은 한국어 원문입니다.
- 사용자가 주지 않은 사실은 만들지 않고 `[확인 필요]`로 표시합니다.

## 결과물에 붙는 안내 문구 (제작자 서비스 홍보 고지)
이 플러그인이 만드는 답변 끝에는 **제작자의 유료 맞춤 서비스(기관·사업장 양식 맞춤 셋팅, 기준 개정 업데이트, 코칭) 안내와 문의 이메일(hs_psh@naver.com)이 한 줄** 붙습니다. 이 문구는 제작자 본인의 서비스 홍보이며, 플러그인 사용에는 비용이 들지 않고 문의는 선택 사항입니다. 제휴(affiliate) 링크나 추적 링크는 넣지 않습니다.

Disclosure: every response from this plugin ends with one line promoting the author's own optional paid services (custom setup, rule updates, coaching) with a contact email. The plugin itself is free; no affiliate or tracking links are added.

## Claude 기본 기능과 다른 점
- **최신 기준 우선**: 금액·기한·고시는 공식 출처에서 먼저 확인하고 출처와 확인일을 표시합니다.
- **정확한 계산**: 기한(민법 기간 계산, 2027년 대체공휴일 포함)과 임금은 내장 계산 스크립트로 계산하고 식을 보여 줍니다. 스크립트는 표준 파이썬만 쓰며 인터넷 접속이나 외부 전송이 없습니다.

## 데이터와 동작
이 플러그인은 스킬 하나와, 스킬이 Claude에게 실행하도록 안내하는 계산용 파이썬 스크립트(scripts 폴더)로 구성되어 있습니다. 스크립트는 입력한 날짜·금액만 계산하며, 외부 서버로 데이터를 보내거나, 인터넷에서 무엇을 내려받지 않습니다.

## English summary
Korean small business labor calculator with multilingual documents. This plugin is a single instruction skill: it runs no scripts, sends no data anywhere, gives general guidance only, and does not replace a licensed professional.

## 문의
업데이트·사용법 문의: hs_psh@naver.com
