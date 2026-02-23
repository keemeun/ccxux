#!/usr/bin/env python3
import xml.etree.ElementTree as ET
from collections import defaultdict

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

def parse_worksheet(strings):
    tree = ET.parse('excel_temp/xl/worksheets/sheet1.xml')
    root = tree.getroot()
    ns = {'main': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
    
    rows_data = []
    for row in root.findall('.//main:row', ns):
        row_num = int(row.get('r'))
        cells = {}
        for cell in row.findall('.//main:c', ns):
            cell_ref = cell.get('r')
            col = cell_ref[0]
            v_elem = cell.find('.//main:v', ns)
            if v_elem is not None:
                idx = int(v_elem.text)
                if idx < len(strings):
                    cells[col] = strings[idx]
        if cells:
            rows_data.append((row_num, cells))
    return rows_data

def structure_data(rows_data):
    groups = defaultdict(list)
    current_frame = None
    
    for row_num, cells in rows_data:
        a_val = cells.get('A', '').strip()
        b_val = cells.get('B', '').strip()
        c_val = cells.get('C', '').strip()
        
        if row_num == 1:
            continue
        
        if a_val and a_val.startswith('[') and ']' in a_val:
            current_frame = a_val
        
        if current_frame:
            groups[current_frame].append({'A': a_val, 'B': b_val, 'C': c_val, 'row': row_num})
    
    return groups

strings = parse_shared_strings()
rows_data = parse_worksheet(strings)
groups = structure_data(rows_data)

# [Dialog] 금칙어 확인 파싱 테스트
frame_title = '[Dialog] 금칙어 확인'
rows = groups[frame_title]

print(f"=== {frame_title} 파싱 테스트 ===")
cases = []
current_case = None

for row in rows:
    a_val = row.get('A', '').strip()
    b_val = row.get('B', '').strip()
    c_val = row.get('C', '').strip()
    
    print(f"처리 중: A='{a_val}', B='{b_val}', C='{c_val}'")
    
    # frame title 자체 행은 건너뛰기
    if a_val == frame_title and b_val in ['title', 'subTitle', 'paragraphTop', 'buttonLabel', 'layer', 'frame title', 'figma_text']:
        print("  -> 건너뜀 (frame title 행)")
        continue
    
    # title 필드 - 새 사례 시작
    if b_val == 'title':
        print("  -> title 필드 발견!")
        if current_case is not None:
            print(f"  -> 이전 사례 저장: {current_case}")
            cases.append(current_case)
        current_case = {'title': c_val, 'subTitle': '', 'buttons': []}
        print(f"  -> 새 사례 시작: {current_case}")
    
    # subTitle 필드
    elif b_val == 'subTitle' and current_case is not None:
        print(f"  -> subTitle 필드 발견: {c_val}")
        if c_val:
            if current_case['subTitle']:
                current_case['subTitle'] += ' ' + c_val
            else:
                current_case['subTitle'] = c_val
    
    # paragraphTop 필드
    elif b_val == 'paragraphTop' and current_case is not None:
        print(f"  -> paragraphTop 필드 발견: {c_val}")
        if c_val:
            if current_case['subTitle']:
                current_case['subTitle'] += ' ' + c_val
            else:
                current_case['subTitle'] = c_val
    
    # buttonLabel 필드
    elif b_val == 'buttonLabel' and current_case is not None:
        print(f"  -> buttonLabel 필드 발견: {c_val}")
        if c_val and c_val not in current_case['buttons']:
            current_case['buttons'].append(c_val)

# 마지막 사례 저장
if current_case is not None:
    print(f"  -> 마지막 사례 저장: {current_case}")
    cases.append(current_case)

print(f"\n=== 최종 결과 ({len(cases)}개 사례) ===")
for i, case in enumerate(cases):
    print(f"사례 {i+1}: {case}")
