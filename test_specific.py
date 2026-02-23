#!/usr/bin/env python3
import xml.etree.ElementTree as ET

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

strings = parse_shared_strings()
rows_data = parse_worksheet(strings)

# [Dialog] 금칙어 확인 관련 행만 출력
print("=== [Dialog] 금칙어 확인 관련 데이터 ===")
for row_num, cells in rows_data:
    a_val = cells.get('A', '').strip()
    if '[Dialog] 금칙어 확인' in a_val or (row_num >= 2 and row_num <= 10):
        print(f"Row {row_num}: A='{a_val}', B='{cells.get('B', '')}', C='{cells.get('C', '')}'")
