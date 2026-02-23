#!/usr/bin/env python3
import xml.etree.ElementTree as ET
import re
from collections import defaultdict

# sharedStrings.xml 파싱
def parse_shared_strings():
    tree = ET.parse('excel_temp/xl/sharedStrings.xml')
    root = tree.getroot()
    strings = []
    for si in root.findall('.//{http://schemas.openxmlformats.org/spreadsheetml/2006/main}si'):
        t_elem = si.find('.//{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t')
        if t_elem is not None and t_elem.text:
            strings.append(t_elem.text)
        else:
            strings.append('')
    return strings

# sheet1.xml 파싱
def parse_worksheet(strings):
    tree = ET.parse('excel_temp/xl/worksheets/sheet1.xml')
    root = tree.getroot()
    
    # 네임스페이스
    ns = {'main': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
    
    rows_data = []
    for row in root.findall('.//main:row', ns):
        row_num = int(row.get('r'))
        cells = {}
        for cell in row.findall('.//main:c', ns):
            cell_ref = cell.get('r')
            col = cell_ref[0]  # A, B, C
            v_elem = cell.find('.//main:v', ns)
            if v_elem is not None:
                idx = int(v_elem.text)
                if idx < len(strings):
                    cells[col] = strings[idx]
        if cells:
            rows_data.append((row_num, cells))
    
    return rows_data

# 데이터 구조화
def structure_data(rows_data):
    # 헤더 찾기
    header_row = rows_data[0][1] if rows_data else {}
    headers = {}
    for col, val in header_row.items():
        headers[col] = val
    
    # 데이터 그룹화 (frame title 기준)
    groups = defaultdict(list)
    current_frame = None
    
    for row_num, cells in rows_data[1:]:  # 헤더 제외
        # A열이 frame title인지 확인 (대괄호로 시작)
        a_val = cells.get('A', '')
        if a_val and a_val.startswith('[') and ']' in a_val:
            current_frame = a_val
            # frame title 행도 데이터에 포함
            groups[current_frame].append(cells)
        elif current_frame:
            groups[current_frame].append(cells)
    
    return groups

# 마크다운 생성
def generate_markdown(groups):
    md_lines = []
    
    for frame_title in sorted(groups.keys()):
        md_lines.append(f"## {frame_title}\n")
        
        data_rows = groups[frame_title]
        current_case = None
        
        for row in data_rows:
            a_val = row.get('A', '')
            b_val = row.get('B', '')
            c_val = row.get('C', '')
            
            # frame title 행은 건너뛰기 (이미 헤더로 사용됨)
            if a_val == frame_title:
                continue
            
            # title 필드인 경우
            if b_val == 'title' or (a_val and not a_val.startswith('[') and b_val and 'title' not in b_val.lower()):
                # 새로운 사례 시작
                if current_case:
                    md_lines.append("\n")
                current_case = {'title': a_val if a_val and not a_val.startswith('[') else '', 'subTitle': '', 'buttons': []}
                
                # title 값 찾기
                if b_val == 'title':
                    current_case['title'] = c_val if c_val else a_val
                elif a_val and not a_val.startswith('['):
                    current_case['title'] = a_val
                    if b_val and b_val != 'title':
                        current_case['subTitle'] = b_val
                
            # subTitle 필드
            elif b_val == 'subTitle' or b_val == 'paragraphTop':
                if current_case:
                    current_case['subTitle'] = c_val if c_val else b_val
            
            # button 필드
            elif b_val == 'buttonLabel' or (c_val and (c_val in ['확인', '취소', '삭제', '거절', '변경하기', '삭제하기', '다음에 하기', '가입하기', '닫기', '차단 해제하기'] or '하기' in c_val or '하기' in b_val)):
                if current_case:
                    button_text = c_val if c_val else b_val
                    if button_text and button_text not in current_case['buttons']:
                        current_case['buttons'].append(button_text)
            
            # 일반 텍스트 (title이 없는 경우)
            elif a_val and not a_val.startswith('[') and b_val and b_val not in ['title', 'subTitle', 'buttonLabel', 'paragraphTop', 'textArea', 'input', 'text', 'layer', 'frame title']:
                if not current_case:
                    current_case = {'title': '', 'subTitle': '', 'buttons': []}
                if not current_case['title']:
                    current_case['title'] = a_val
                if not current_case['subTitle'] and b_val:
                    current_case['subTitle'] = b_val
                if c_val and c_val not in current_case['buttons'] and c_val not in ['title', 'subTitle', 'buttonLabel']:
                    current_case['buttons'].append(c_val)
        
        # 마지막 사례 출력
        if current_case:
            output_case(md_lines, current_case)
            md_lines.append("\n")
    
    return '\n'.join(md_lines)

def output_case(md_lines, case):
    if case['title']:
        md_lines.append(f"### {case['title']}")
    if case['subTitle']:
        md_lines.append(f"\n**subTitle:** {case['subTitle']}")
    if case['buttons']:
        md_lines.append(f"\n**button:** {', '.join(case['buttons'])}")

if __name__ == '__main__':
    strings = parse_shared_strings()
    rows_data = parse_worksheet(strings)
    groups = structure_data(rows_data)
    markdown = generate_markdown(groups)
    print(markdown)
