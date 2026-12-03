#!/usr/bin/env python3
"""소규모 사업장 임금 계산기 (식 공개). 표준 라이브러리만 사용.

사용법 (키=값):
  python3 kr_wage.py weekly hours=22 wage=10700 [days=5] [five_plus=1] [year=2027]
      주휴수당·주급·월 환산액·최저임금 충족 여부
  python3 kr_wage.py overtime wage=12000 ot=10 night=4 holiday=8 holiday_over8=2 five_plus=1
      연장·야간·휴일 가산수당 (5인 미만이면 가산 없음)
  python3 kr_wage.py severance avg_daily=120000 days=800 weekly_hours=40
      퇴직금 (1년 이상, 주 15시간 이상)
  python3 kr_wage.py annual_leave years=3 [five_plus=1]
      연차휴가 일수 (5인 미만은 법정 연차 미적용)
"""
import sys, math

MIN_WAGE = {2026: 10320, 2027: 10700}  # 시간급, 고용노동부 고시

def kv(args):
    d = {}
    for a in args:
        k, v = a.split("="); d[k] = float(v)
    return d

def won(x): return f"{math.floor(x + 0.5):,}원"

def weekly(p):
    h, w = p["hours"], p["wage"]; yr = int(p.get("year", 2027))
    paid_h = min(h, 40) / 40 * 8 if h >= 15 else 0
    ju = paid_h * w
    print(f"[주휴수당] 1주 소정근로 {h:g}시간 {'≥' if h>=15 else '<'} 15시간 → " + (f"({min(h,40):g} ÷ 40) × 8 = {paid_h:g}시간 × {w:,.0f}원 = {won(ju)}" if h >= 15 else "주휴수당 없음"))
    print(f"[주급] {h:g} × {w:,.0f} + 주휴 {won(ju)} = {won(h*w+ju)}")
    month_h = (h + paid_h) * 365 / 7 / 12
    print(f"[월 환산] (주 {h:g} + 주휴 {paid_h:g}) × 365 ÷ 7 ÷ 12 = {month_h:.1f}시간 → {won(month_h*w)}" + (" (실무 관행: 주 40시간이면 209시간)" if h>=40 else ""))
    mw = MIN_WAGE.get(yr)
    if mw: print(f"[최저임금 {yr}] 시간급 {mw:,}원 → {'충족' if w >= mw else '미달! 즉시 조정 필요'}")
    else: print(f"[최저임금] {yr}년 고시 금액 데이터 없음 — 고용노동부 고시 확인")
    print("※ 개근 요건, 결근, 소정근로시간 변경 등은 반영하지 않은 기본 계산입니다.")

def overtime(p):
    w = p["wage"]; five = p.get("five_plus", 1) >= 1
    ot, ni, ho, ho8 = p.get("ot", 0), p.get("night", 0), p.get("holiday", 0), p.get("holiday_over8", 0)
    base = (ot + ni + ho + ho8) * w
    if not five:
        print(f"[5인 미만] 가산수당 미적용 → 기본임금만: {won(base)}  (단, 실제 일한 시간에 대한 임금은 지급)"); return
    add = ot*w*0.5 + ni*w*0.5 + ho*w*0.5 + ho8*w*1.0
    print(f"[기본분] (연장 {ot:g} + 야간 {ni:g} + 휴일 {ho:g} + 휴일8h초과 {ho8:g})시간 × {w:,.0f} = {won(base)}")
    print(f"[가산분] 연장 {ot:g}×50% + 야간 {ni:g}×50% + 휴일(8h 이내) {ho:g}×50% + 휴일 8h 초과 {ho8:g}×100% = {won(add)}")
    print(f"[합계] {won(base+add)}  ※ 야간이 연장과 겹치면 가산이 중복 적용될 수 있으니 시간을 나눠 입력")

def severance(p):
    if p.get("weekly_hours", 40) < 15 or p["days"] < 365:
        print("[퇴직금] 계속근로 1년 미만 또는 4주 평균 주 15시간 미만 → 법정 퇴직금 대상 아님"); return
    s = p["avg_daily"] * 30 * p["days"] / 365
    print(f"[퇴직금] 1일 평균임금 {p['avg_daily']:,.0f} × 30 × ({p['days']:g} ÷ 365) = {won(s)}")
    print("※ 1일 평균임금 = 퇴직 전 3개월 임금총액 ÷ 그 기간 총일수 (통상임금보다 낮으면 통상임금 적용)")

def annual_leave(p):
    if p.get("five_plus", 1) < 1:
        print("[5인 미만] 법정 연차휴가 미적용 (회사 규정 확인)"); return
    y = int(p["years"])
    if y < 1: print("[1년 미만] 1개월 개근마다 1일, 최대 11일"); return
    days = min(15 + (y - 1) // 2, 25)
    print(f"[연차] 근속 만 {y}년 이상, 직전 1년 출근율 80% 이상 → 15 + (({y}-1)÷2 버림) = {days}일 (최대 25일)")

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] in ("-h","--help"): print(__doc__); sys.exit()
    {"weekly": weekly, "overtime": overtime, "severance": severance, "annual_leave": annual_leave}[a[0]](kv(a[1:]))
