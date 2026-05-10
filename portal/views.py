from datetime import timedelta

from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.utils import timezone


def _common_context(request: HttpRequest) -> dict:
    now = timezone.localtime()
    next_day = (now + timedelta(days=1)).strftime("%Y.%m.%d")
    business_no = request.session.get("business_no", "")
    return {
        "asset_base": "https://ebid.kr.or.kr",
        "server_date": now.strftime("%Y.%m.%d"),
        "next_date": next_day,
        "server_time": now.strftime("%H:%M:%S"),
        "is_logged_in": bool(business_no),
        "business_no": business_no,
    }


def home(request: HttpRequest) -> HttpResponse:
    return render(request, "portal/home.html", _common_context(request))


def login(request: HttpRequest) -> HttpResponse:
    business_no = (request.POST.get("business_no") or "").strip()
    if business_no:
        request.session["business_no"] = business_no
    return redirect("home")


def logout(request: HttpRequest) -> HttpResponse:
    request.session.pop("business_no", None)
    return redirect("home")


def contract_list(request: HttpRequest) -> HttpResponse:
    if not request.session.get("business_no"):
        return redirect("home")
    context = _common_context(request)
    context["contract_rows"] = [
        {
            "id": 1,
            "notice_type": "구매",
            "contract_type": "변경",
            "contract_no": "2024-3-010-202502-04",
            "name": "공항철도 T2 연결철도 용유차량기지변전소 전력용변압기 제조설치(제2차)",
            "amount": "610,849,096원",
            "date": "2025-07-28",
            "manager": "배소연",
        },
        {
            "id": 2,
            "notice_type": "구매",
            "contract_type": "변경",
            "contract_no": "2024-3-010-202502-03",
            "name": "공항철도 T2 연결철도 용유차량기지변전소 전력용변압기 제조설치(제2차)",
            "amount": "637,972,896원",
            "date": "2025-06-20",
            "manager": "배소연",
        },
        {
            "id": 3,
            "notice_type": "구매",
            "contract_type": "변경",
            "contract_no": "2024-3-010-202502-02",
            "name": "공항철도 T2 연결철도 용유차량기지변전소 전력용변압기 제조설치(제2차)",
            "amount": "637,972,896원",
            "date": "2025-03-24",
            "manager": "배소연",
        },
        {
            "id": 4,
            "notice_type": "구매",
            "contract_type": "차수",
            "contract_no": "2024-3-010-202502-01",
            "name": "공항철도 T2 연결철도 용유차량기지변전소 전력용변압기 제조설치(제2차)",
            "amount": "637,972,896원",
            "date": "2025-02-28",
            "manager": "김경문",
        },
        {
            "id": 5,
            "notice_type": "구매",
            "contract_type": "변경",
            "contract_no": "2024-3-010-202401-01",
            "name": "공항철도 T2 연결철도 용유차량기지변전소 전력용변압기 제조설치(제1차)",
            "amount": "2,791,690,704원",
            "date": "2024-03-27",
            "manager": "장철문",
        },
        {
            "id": 6,
            "notice_type": "구매",
            "contract_type": "신규",
            "contract_no": "2024-3-010-202401-00",
            "name": "공항철도 T2 연결철도 용유차량기지변전소 전력용변압기 제조설치(제1차)",
            "amount": "941,399,580원",
            "date": "2024-02-16",
            "manager": "장철문",
        },
    ]
    return render(request, "portal/contract_list.html", context)


def contract_detail(request: HttpRequest, contract_id: int) -> HttpResponse:
    if not request.session.get("business_no"):
        return redirect("home")
    context = _common_context(request)
    context["contract"] = {
        "id": contract_id,
        "status_text": "완료",
        "ldm_no": "0000000000060000000414650",
        "manage_dept": "GTX본부/자재계약",
        "contract_dept": "본사/구매계약파트",
        "doc_title": "물 품 구 매 변 경 계 약 서",
        "contract_no": "2024-3-010-202401-01",
        "manage_no": "2024-2042",
        "wp_code": "155859Y13C",
        "item_name": "공항철도 T2 연결철도 용유차량기지변전소 전력용변압기 제조설치(제1차)",
        "before_total": "3,429,663,600",
        "after_total": "3,429,663,600",
        "this_round": "2,791,690,704",
    }
    return render(request, "portal/contract_detail.html", context)
