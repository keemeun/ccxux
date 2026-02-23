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
        
        # frame title 찾기 (대괄호로 시작하고 A열에 있음)
        if a_val and a_val.startswith('[') and ']' in a_val:
            current_frame = a_val
            # frame title 행도 데이터에 포함 (나중에 필터링)
            groups[current_frame].append({'A': a_val, 'B': b_val, 'C': c_val, 'row': row_num})
        elif current_frame and (a_val or b_val or c_val):
            # 같은 frame title이 A열에 계속 있는 경우도 같은 그룹
            if a_val == current_frame or (a_val and not a_val.startswith('[')):
                groups[current_frame].append({'A': a_val, 'B': b_val, 'C': c_val, 'row': row_num})
            else:
                # 새로운 frame title이 시작됨
                if a_val and a_val.startswith('[') and ']' in a_val:
                    current_frame = a_val
                    groups[current_frame].append({'A': a_val, 'B': b_val, 'C': c_val, 'row': row_num})
    
    return groups

def generate_markdown(groups):
    md_lines = []
    
    for frame_title in sorted(groups.keys()):
        md_lines.append(f"## {frame_title}\n")
        
        rows = groups[frame_title]
        current_case = {'title': '', 'subTitle': '', 'buttons': []}
        
        for row in rows:
            a_val = row.get('A', '').strip()
            b_val = row.get('B', '').strip()
            c_val = row.get('C', '').strip()
            
            # frame title 행은 건너뛰기
            if a_val == frame_title and b_val in ['title', 'subTitle', 'paragraphTop', 'buttonLabel', 'layer', 'frame title']:
                continue
            
            # title 필드
            if b_val == 'title':
                if current_case['title'] or current_case['subTitle'] or current_case['buttons']:
                    # 이전 사례 출력
                    output_case(md_lines, current_case)
                    md_lines.append("")
                current_case = {'title': c_val, 'subTitle': '', 'buttons': []}
            
            # subTitle 또는 paragraphTop 필드
            elif b_val in ['subTitle', 'paragraphTop']:
                if c_val:
                    if current_case['subTitle']:
                        current_case['subTitle'] += ' ' + c_val
                    else:
                        current_case['subTitle'] = c_val
            
            # buttonLabel 필드
            elif b_val == 'buttonLabel':
                if c_val and c_val not in current_case['buttons']:
                    current_case['buttons'].append(c_val)
            
            # title이 없는 경우 (예: 이미지 제외 안내)
            elif not current_case['title'] and a_val and not a_val.startswith('[') and b_val not in ['title', 'subTitle', 'buttonLabel', 'paragraphTop', 'textArea', 'input', 'text', 'layer', 'frame title']:
                if b_val == 'paragraphTop':
                    current_case['subTitle'] = c_val if c_val else ''
                elif b_val == 'buttonLabel':
                    if c_val:
                        current_case['buttons'].append(c_val)
        
        # 마지막 사례 출력
        if current_case['title'] or current_case['subTitle'] or current_case['buttons']:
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
    md_lines.append("")

if __name__ == '__main__':
    strings = parse_shared_strings()
    rows_data = parse_worksheet(strings)
    groups = structure_data(rows_data)
    markdown = generate_markdown(groups)
    print(markdown)
