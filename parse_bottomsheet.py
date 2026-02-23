#!/usr/bin/env python3
"""
bottomsheet.xlsx 파일을 읽어서 Markdown 형식으로 변환하는 스크립트
"""
import sys
import os

try:
    import openpyxl
except ImportError:
    print("ERROR: openpyxl이 필요합니다. 다음 명령어로 설치하세요:", file=sys.stderr)
    print("pip3 install openpyxl", file=sys.stderr)
    sys.exit(1)

def read_excel(file_path):
    """엑셀 파일을 읽어서 데이터를 반환"""
    wb = openpyxl.load_workbook(file_path)
    ws = wb.active
    
    # 모든 데이터 읽기
    data = []
    for row in ws.iter_rows(values_only=True):
        if any(cell is not None for cell in row):
            data.append([cell if cell is not None else '' for cell in row])
    
    return data

def parse_bottomsheet_data(data):
    """엑셀 데이터를 파싱하여 BottomSheet 정보 추출"""
    bottomsheets = []
    current_sheet = None
    
    i = 0
    while i < len(data):
        row = data[i]
        
        # 빈 행 건너뛰기
        if not any(str(cell).strip() for cell in row if cell):
            i += 1
            continue
        
        # BottomSheet 이름/프레임명 찾기 (대괄호로 시작하는 경우)
        first_cell = str(row[0]).strip() if row[0] else ''
        
        if first_cell.startswith('[') and ']' in first_cell:
            # 새로운 BottomSheet 시작
            if current_sheet:
                bottomsheets.append(current_sheet)
            
            current_sheet = {
                'name': first_cell,
                'context': '',
                'has_title': False,
                'title_text': '',
                'body_text': '',
                'has_button': False,
                'button_text': '',
                'additional_info': ''
            }
            i += 1
            continue
        
        # 현재 BottomSheet에 데이터 추가
        if current_sheet:
            # 컬럼 구조 파악 (일반적으로 A: 필드명, B: 값 또는 B: 필드명, C: 값)
            # 여러 패턴을 시도
            field_name = ''
            field_value = ''
            
            # 패턴 1: A열에 필드명, B열에 값
            if len(row) >= 2:
                col_a = str(row[0]).strip() if row[0] else ''
                col_b = str(row[1]).strip() if row[1] else ''
                
                # 필드명 패턴 확인
                if col_a and col_b:
                    field_name = col_a.lower()
                    field_value = col_b
                elif col_b and not col_a:
                    # A열이 비어있고 B열에 값이 있는 경우
                    field_value = col_b
            
            # 패턴 2: B열에 필드명, C열에 값
            if len(row) >= 3:
                col_b = str(row[1]).strip() if row[1] else ''
                col_c = str(row[2]).strip() if row[2] else ''
                
                if col_b and col_c:
                    field_name = col_b.lower()
                    field_value = col_c
            
            # 필드명에 따라 정보 추출
            if field_name:
                if '맥락' in field_name or 'context' in field_name or '사용' in field_name:
                    current_sheet['context'] = field_value
                elif '타이틀' in field_name or 'title' in field_name:
                    if field_value:
                        current_sheet['has_title'] = True
                        current_sheet['title_text'] = field_value
                elif '본문' in field_name or 'body' in field_name or '내용' in field_name or 'paragraph' in field_name:
                    if current_sheet['body_text']:
                        current_sheet['body_text'] += ' ' + field_value
                    else:
                        current_sheet['body_text'] = field_value
                elif '버튼' in field_name or 'button' in field_name:
                    if field_value:
                        current_sheet['has_button'] = True
                        if current_sheet['button_text']:
                            current_sheet['button_text'] += ', ' + field_value
                        else:
                            current_sheet['button_text'] = field_value
                elif '설명' in field_name or '주의' in field_name or '안내' in field_name or 'info' in field_name or 'note' in field_name:
                    if current_sheet['additional_info']:
                        current_sheet['additional_info'] += ' ' + field_value
                    else:
                        current_sheet['additional_info'] = field_value
            elif field_value and not field_name:
                # 필드명이 없고 값만 있는 경우, 본문 텍스트로 간주
                if current_sheet['body_text']:
                    current_sheet['body_text'] += ' ' + field_value
                else:
                    current_sheet['body_text'] = field_value
        
        i += 1
    
    # 마지막 BottomSheet 추가
    if current_sheet:
        bottomsheets.append(current_sheet)
    
    return bottomsheets

def generate_markdown(bottomsheets):
    """BottomSheet 정보를 Markdown 형식으로 변환"""
    md_lines = []
    
    for sheet in bottomsheets:
        # 섹션 헤더
        md_lines.append(f"## {sheet['name']}\n")
        
        # 사용 맥락
        md_lines.append(f"- 사용 맥락: {sheet['context'] if sheet['context'] else ''}")
        
        # 타이틀 유무
        md_lines.append(f"- 타이틀 유무: {'있음' if sheet['has_title'] else '없음'}")
        
        # 타이틀 텍스트
        md_lines.append(f"- 타이틀 텍스트: {sheet['title_text']}")
        
        # 본문 텍스트
        md_lines.append(f"- 본문 텍스트: {sheet['body_text']}")
        
        # 버튼 유무
        md_lines.append(f"- 버튼 유무: {'있음' if sheet['has_button'] else '없음'}")
        
        # 버튼 텍스트
        md_lines.append(f"- 버튼 텍스트: {sheet['button_text']}")
        
        # 보조 설명 / 주의 문구
        md_lines.append(f"- 보조 설명 / 주의 문구(있다면): {sheet['additional_info'] if sheet['additional_info'] else ''}")
        
        md_lines.append("")  # 빈 줄
    
    return '\n'.join(md_lines)

def main():
    excel_path = '/Users/user/Desktop/UX/bottomsheet/bottomsheet.xlsx'
    
    if not os.path.exists(excel_path):
        print(f"ERROR: 파일을 찾을 수 없습니다: {excel_path}", file=sys.stderr)
        sys.exit(1)
    
    # 엑셀 파일 읽기
    print("엑셀 파일 읽는 중...", file=sys.stderr)
    data = read_excel(excel_path)
    
    # 디버깅: 첫 몇 행 출력
    print(f"총 {len(data)}행 읽음", file=sys.stderr)
    print("첫 5행 샘플:", file=sys.stderr)
    for i, row in enumerate(data[:5]):
        print(f"  {i+1}: {row}", file=sys.stderr)
    
    # 데이터 파싱
    print("데이터 파싱 중...", file=sys.stderr)
    bottomsheets = parse_bottomsheet_data(data)
    
    print(f"{len(bottomsheets)}개의 BottomSheet 발견", file=sys.stderr)
    
    # Markdown 생성
    markdown = generate_markdown(bottomsheets)
    
    # 출력
    print(markdown)

if __name__ == '__main__':
    main()
