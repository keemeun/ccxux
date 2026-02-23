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

def generate_markdown(groups):
    md_lines = []
    
    for frame_title in sorted(groups.keys()):
        md_lines.append(f"## {frame_title}\n")
        
        rows = groups[frame_title]
        cases = []
        current_case = None
        
        for row in rows:
            a_val = row.get('A', '').strip()
            b_val = row.get('B', '').strip()
            c_val = row.get('C', '').strip()
            
            # frame title 자체 행은 건너뛰기 (B열이 'frame title', 'layer', 'figma_text'인 경우만)
            if a_val == frame_title and b_val in ['layer', 'frame title', 'figma_text']:
                continue
            
            # title 필드 - 새 사례 시작
            if b_val == 'title':
                # 이전 사례 저장
                if current_case is not None:
                    cases.append(current_case)
                # 새 사례 시작
                # 이미 title이 있으면 합치기 (예: 프로필 생성)
                if current_case is not None and current_case['title']:
                    current_case['title'] += ' ' + c_val
                else:
                    current_case = {'title': c_val, 'subTitle': '', 'buttons': []}
            
            # subTitle 필드
            elif b_val == 'subTitle' and current_case is not None:
                if c_val:
                    if current_case['subTitle']:
                        current_case['subTitle'] += ' ' + c_val
                    else:
                        current_case['subTitle'] = c_val
            
            # paragraphTop 필드 (subTitle로 처리)
            elif b_val == 'paragraphTop':
                # title이 없는 경우 paragraphTop을 title로 사용
                if current_case is None:
                    current_case = {'title': '', 'subTitle': c_val, 'buttons': []}
                elif current_case is not None:
                    if c_val:
                        if current_case['subTitle']:
                            current_case['subTitle'] += ' ' + c_val
                        else:
                            current_case['subTitle'] = c_val
            
            # textArea 필드 (subTitle로 처리)
            elif b_val == 'textArea' and current_case is not None:
                if c_val:
                    if current_case['subTitle']:
                        current_case['subTitle'] += ' ' + c_val
                    else:
                        current_case['subTitle'] = c_val
            
            # buttonLabel 필드
            elif b_val == 'buttonLabel' and current_case is not None:
                if c_val and c_val not in current_case['buttons']:
                    current_case['buttons'].append(c_val)
        
        # 마지막 사례 저장
        if current_case is not None:
            cases.append(current_case)
        
        # title이 없는 경우 처리 (예: 이미지 제외 안내, 검색어 삭제 확인)
        if not cases and current_case is None:
            fallback_case = {'title': '', 'subTitle': '', 'buttons': []}
            for row in rows:
                a_val = row.get('A', '').strip()
                b_val = row.get('B', '').strip()
                c_val = row.get('C', '').strip()
                
                if a_val == frame_title:
                    continue
                
                if b_val == 'paragraphTop' and c_val:
                    if fallback_case['subTitle']:
                        fallback_case['subTitle'] += ' ' + c_val
                    else:
                        fallback_case['subTitle'] = c_val
                elif b_val == 'textArea' and c_val:
                    if fallback_case['subTitle']:
                        fallback_case['subTitle'] += ' ' + c_val
                    else:
                        fallback_case['subTitle'] = c_val
                elif b_val == 'buttonLabel' and c_val:
                    if c_val not in fallback_case['buttons']:
                        fallback_case['buttons'].append(c_val)
            
            if fallback_case['subTitle'] or fallback_case['buttons']:
                cases.append(fallback_case)
        
        # current_case가 남아있는 경우 추가
        if current_case is not None and current_case not in cases:
            cases.append(current_case)
        
        # 중복 제거
        unique_cases = []
        seen = set()
        for case in cases:
            key = (case['title'], case['subTitle'], tuple(sorted(case['buttons'])))
            if key not in seen:
                seen.add(key)
                unique_cases.append(case)
        
        # 사례 출력
        for case in unique_cases:
            output_case(md_lines, case)
        
        md_lines.append("\n")
    
    return '\n'.join(md_lines)

def output_case(md_lines, case):
    if case['title']:
        md_lines.append(f"### {case['title']}")
    if case['subTitle']:
        md_lines.append(f"\n**subTitle:** {case['subTitle']}")
    if case['buttons']:
        md_lines.append(f"\n**button:** {', '.join(case['buttons'])}")
    md_lines.append("")

if __name__ == '__main__':
    strings = parse_shared_strings()
    rows_data = parse_worksheet(strings)
    groups = structure_data(rows_data)
    markdown = generate_markdown(groups)
    print(markdown)
