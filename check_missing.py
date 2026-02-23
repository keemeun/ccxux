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

# 누락된 데이터 확인
for frame in ['[Dialog] 검색어 삭제 확인', '[Dialog] 이미지 제외 안내', '[Dialog] 운영 원칙 위반 안내', '[Dialog] 프로필 생성']:
    if frame in groups:
        print(f"\n=== {frame} ===")
        for row in groups[frame]:
            print(f"Row {row['row']}: A='{row['A']}', B='{row['B']}', C='{row['C']}'")
