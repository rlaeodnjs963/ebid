from datetime import timedelta

from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.utils import timezone


def _common_context(request: HttpRequest) -> dict:
    now = timezone.localtime()
    next_day = (now + timedelta(days=1)).strftime("%Y.%m.%d")
    session_business_no = request.session.get("business_no", "")
    # 화면 표시명은 원본과 동일하게 고정(입력한 사업자번호는 세션에만 보관)
    display_name = "일진전기" if session_business_no else ""
    return {
        "asset_base": "https://ebid.kr.or.kr",
        "server_date": now.strftime("%Y.%m.%d"),
        "next_date": next_day,
        "server_time": now.strftime("%H:%M:%S"),
        "is_logged_in": bool(session_business_no),
        "business_no": display_name,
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


# 계약 상세: page/1.html ~ page/6.html 과 동일한 표시 데이터 (contract/<id>/)
_CONTRACT_SPECS: dict[int, dict] = {
    1: {
        "form_layout": "change",
        "g2b_ref": "2024-3-010-000000-04",
        "ldm_no": "0000000000060000000433290",
        "manage_dept": "GTX본부/자재계약",
        "contract_dept": "본사/구매계약파트",
        "doc_title_longterm": False,
        "contract_no": "2024-3-010-202502-04",
        "manage_no": "2025-3790",
        "wp_code": "155859Y13C",
        "round_label": "02",
        "item_name": "공항철도 T2 연결철도 용유차량기지변전소 전력용변압기 제조설치(제2차)",
        "before_total_line": "금삼십사억이천구백육십육만삼천육백원 (\\ 3,429,663,600)",
        "before_round_line": "금육억삼천칠백구십칠만이천팔백구십육원 (\\ 637,972,896)",
        "add_total_line": "금이천칠백일십이만삼천팔백원 (\\ -27,123,800)",
        "add_round_line": "금이천칠백일십이만삼천팔백원 (\\ -27,123,800)",
        "after_total_line": "금삼십사억이백오십삼만구천팔백원 (\\ 3,402,539,800)",
        "after_round_line": "금육억일천팔십사만구천구십육원 (\\ 610,849,096)",
        "extra_deposit_line": "금원 (\\ 0)",
        "delivery_before_total": "2025-07-30",
        "delivery_before_round": "2025-07-30",
        "delivery_after_total": "2025-07-30",
        "delivery_after_round": "2025-07-30",
        "notes": "총 계약기간: 2024.02.16.~2025.07.30. (변경없음)\n※붙임서류 외 기타 계약조건은 이전 계약과 동일함",
        "attachment_list_text": "계약요청문서 각 1부.",
        "sign_date": "2025년 07월 28일",
        "pledge_clause": "국가철도공단과 계약상대자는 상호 대등한 입장에서 붙임의 계약문서에 의하여 위의 물품에 대한 구매(제조)계약을 체결하고 신의에 따라 성실히 계약상의 의무를 이행할 것을 확약한다.",
        "phone": "0237778226",
        "sign_officer": "분임계약담당 송혜춘",
        "show_secret_nda_button": False,
        "popup_files": [
            ("계약요청문서", "2. 제작공정표_00.xlsx"),
        ],
    },
    2: {
        "form_layout": "change",
        "g2b_ref": "2024-3-010-000000-03",
        "ldm_no": "0000000000060000000431546",
        "manage_dept": "GTX본부/자재계약",
        "contract_dept": "본사/구매계약파트",
        "doc_title_longterm": False,
        "contract_no": "2024-3-010-202502-03",
        "manage_no": "2025-3272",
        "wp_code": "155859Y13C",
        "round_label": "02",
        "item_name": "공항철도 T2 연결철도 용유차량기지변전소 전력용변압기 제조설치(제2차)",
        "before_total_line": "금삼십사억이천구백육십육만삼천육백원 (\\ 3,429,663,600)",
        "before_round_line": "금육억삼천칠백구십칠만이천팔백구십육원 (\\ 637,972,896)",
        "add_total_line": "금원 (\\ 0)",
        "add_round_line": "금원 (\\ 0)",
        "after_total_line": "금삼십사억이천구백육십육만삼천육백원 (\\ 3,429,663,600)",
        "after_round_line": "금육억삼천칠백구십칠만이천팔백구십육원 (\\ 637,972,896)",
        "extra_deposit_line": "금원 (\\ 0)",
        "delivery_before_total": "2025-06-30",
        "delivery_before_round": "2025-06-30",
        "delivery_after_total": "2025-07-30",
        "delivery_after_round": "2025-07-30",
        "notes": "총 계약기간: 2024.02.16.~2025.07.30.",
        "attachment_list_text": "계약요청문서 각 1부.",
        "sign_date": "2025년 06월 20일",
        "pledge_clause": "국가철도공단과 계약상대자는 상호 대등한 입장에서 붙임의 계약문서에 의하여 위의 물품에 대한 구매(제조)계약을 체결하고 신의에 따라 성실히 계약상의 의무를 이행할 것을 확약한다.",
        "phone": "0237778226",
        "sign_officer": "분임계약담당 송혜춘",
        "show_secret_nda_button": False,
        "popup_files": [
            ("계약요청문서", "계약변경 관련 첨부(2차)"),
        ],
    },
    3: {
        "form_layout": "change",
        "g2b_ref": "2024-3-010-000000-02",
        "ldm_no": "0000000000060000000428092",
        "manage_dept": "GTX본부/자재계약",
        "contract_dept": "본사/구매계약파트",
        "doc_title_longterm": False,
        "contract_no": "2024-3-010-202502-02",
        "manage_no": "2025-1572",
        "wp_code": "155859Y13C",
        "round_label": "02",
        "item_name": "공항철도 T2 연결철도 용유차량기지변전소 전력용변압기 제조설치(제2차)",
        "before_total_line": "금삼십사억이천구백육십육만삼천육백원 (\\ 3,429,663,600)",
        "before_round_line": "금육억삼천칠백구십칠만이천팔백구십육원 (\\ 637,972,896)",
        "add_total_line": "금원 (\\ 0)",
        "add_round_line": "금원 (\\ 0)",
        "after_total_line": "금삼십사억이천구백육십육만삼천육백원 (\\ 3,429,663,600)",
        "after_round_line": "금육억삼천칠백구십칠만이천팔백구십육원 (\\ 637,972,896)",
        "extra_deposit_line": "금원 (\\ 0)",
        "delivery_before_total": "2025-03-31",
        "delivery_before_round": "2025-03-31",
        "delivery_after_total": "2025-06-30",
        "delivery_after_round": "2025-06-30",
        "notes": "총 구매기간: 2024.02.16.~2025.06.30. (증 91일)",
        "attachment_list_text": "계약요청문서 각 1부.",
        "sign_date": "2025년 03월 24일",
        "pledge_clause": "국가철도공단과 계약상대자는 상호 대등한 입장에서 붙임의 계약문서에 의하여 위의 물품에 대한 구매(제조)계약을 체결하고 신의에 따라 성실히 계약상의 의무를 이행할 것을 확약한다.",
        "phone": "0237778226",
        "sign_officer": "분임계약담당 송혜춘",
        "show_secret_nda_button": False,
        "popup_files": [
            ("계약요청문서", "납기연장 등 관련 첨부"),
        ],
    },
    4: {
        "form_layout": "longterm",
        "g2b_ref": "2024-3-010-000000-01",
        "ldm_no": "0000000000060000000427043",
        "manage_dept": "GTX본부/자재계약",
        "contract_dept": "본사/구매계약파트",
        "doc_title_longterm": True,
        "contract_no": "2024-3-010-202502-01",
        "manage_no": "2025-0559",
        "wp_code": "155859Y13C",
        "item_name": "공항철도 T2 연결철도 용유차량기지변전소 전력용변압기 제조설치(제2차)",
        "lt_contract_line": "금육억삼천칠백구십칠만이천팔백구십육원 (\\ 637,972,896)",
        "lt_total_manufacturing_line": "금삼십사억이천구백육십육만삼천육백원 (\\ 3,429,663,600)",
        "lt_deposit_line": "금원 (\\ 0)",
        "lt_delivery_date": "2025년 03월 31일",
        "lt_total_delivery_date": "2025년 03월 31일",
        "notes": "붙임서류를 제외한 모든 계약조건은 당초계약과 동일하며 별도로 첨부하지 않습니다.",
        "attachment_list_text": "계약요청문서 각 1부.",
        "sign_date": "2025년 02월 28일",
        "pledge_clause": "국가철도공단과 계약상대자는 상호 대등한 입장에서 붙임의 계약문서에 의하여 위의 물품에 대한 구매(제조)계약을 체결하고 신의에 따라 성실히 계약상의 의무를 이행할 것을 확약한다.",
        "phone": "02-3777-8226",
        "sign_officer": "계약담당 이현철",
        "show_secret_nda_button": False,
        "popup_files": [
            ("계약요청문서", "제조설치내역서(총계약)"),
        ],
    },
    5: {
        "form_layout": "change",
        "g2b_ref": "2024-3-010-000000-01",
        "ldm_no": "0000000000060000000414650",
        "manage_dept": "GTX본부/자재계약",
        "contract_dept": "본사/구매계약파트",
        "doc_title_longterm": False,
        "contract_no": "2024-3-010-202401-01",
        "manage_no": "2024-2042",
        "wp_code": "155859Y13C",
        "round_label": "01",
        "item_name": "공항철도 T2 연결철도 용유차량기지변전소 전력용변압기 제조설치(제1차)",
        "before_total_line": "금삼십사억이천구백육십육만삼천육백원 (\\ 3,429,663,600)",
        "before_round_line": "금구억사천일백삼십구만구천오백팔십원 (\\ 941,399,580)",
        "add_total_line": "금원 (\\ 0)",
        "add_round_line": "금일십팔억오천이십구만일천일백이십사원 (\\ 1,850,291,124)",
        "after_total_line": "금삼십사억이천구백육십육만삼천육백원 (\\ 3,429,663,600)",
        "after_round_line": "금이십칠억구천일백육십구만칠백사원 (\\ 2,791,690,704)",
        "extra_deposit_line": "금원 (\\ 0)",
        "delivery_before_total": "2025-01-31",
        "delivery_before_round": "2024-12-31",
        "delivery_after_total": "2025-03-31",
        "delivery_after_round": "2024-12-31",
        "notes": "붙임서류를 제외한 모든 계약조건은 당초계약과 동일하며 별도로 첨부하지 않습니다.",
        "attachment_list_text": "변경계약요청문서 각 1부.",
        "sign_date": "2024년 03월 27일",
        "pledge_clause": "국가철도공단과 계약상대자는 상호 대등한 입장에서 붙임의 계약문서에 의하여 위의 물품에 대한 구매(제조)계약을 체결하고 신의에 따라 성실히 계약상의 의무를 이행할 것을 확약한다.",
        "phone": "02-3777-8226",
        "sign_officer": "계약담당 성영석",
        "show_secret_nda_button": False,
        "popup_files": [
            ("변경계약요청문서", "변경계약요청문서(일괄)"),
        ],
    },
    6: {
        "form_layout": "longterm",
        "g2b_ref": "2024-3-010-000000-00",
        "ldm_no": "0000000000060000000412906",
        "manage_dept": "수도권/자재계약",
        "contract_dept": "본사/구매계약파트",
        "doc_title_longterm": True,
        "contract_no": "2024-3-010-202401-00",
        "manage_no": "2024-0529",
        "wp_code": "155859Y13C",
        "item_name": "공항철도 T2 연결철도 용유차량기지변전소 전력용변압기 제조설치(제1차)",
        "lt_contract_line": "금구억사천일백삼십구만구천오백팔십원 (\\ 941,399,580)",
        "lt_total_manufacturing_line": "금삼십사억이천구백육십육만삼천육백원 (\\ 3,429,663,600)",
        "lt_deposit_line": "금일억칠천일백사십팔만삼천일백팔십원 (\\ 171,483,180)",
        "lt_delivery_date": "2024년 12월 31일",
        "lt_total_delivery_date": "2025년 01월 31일",
        "notes": "",
        "attachment_list_text": "계약요청문서 각 1부.",
        "sign_date": "2024년 02월 16일",
        "pledge_clause": "국가철도공단과 계약상대자는 상호 대등한 입장에서 붙임의 계약문서에 의하여 위의 물품에 대한 구매(제조)계약을 체결하고 신의에 따라 성실히 계약상의 의무를 이행할 것을 확약한다.",
        "phone": "02-3777-8306",
        "sign_officer": "계약담당 성영석",
        "show_secret_nda_button": True,
        "popup_files": [
            ("계약요청문서", "물품구매 추가특수조건"),
        ],
    },
}


def contract_detail(request: HttpRequest, contract_id: int) -> HttpResponse:
    if not request.session.get("business_no"):
        return redirect("home")
    spec = _CONTRACT_SPECS.get(contract_id)
    if spec is None:
        return redirect("contract_list")
    context = _common_context(request)
    c = {"id": contract_id, "status_text": "완료", **spec}
    c["popup_file_rows"] = [{"doc": a, "file": b} for a, b in c["popup_files"]]
    context["contract"] = c
    return render(request, "portal/contract_detail.html", context)
