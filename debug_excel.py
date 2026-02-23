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

# 첫 20개 행 출력
print("첫 20개 행 데이터:")
for i, (row_num, cells) in enumerate(rows_data[:20]):
    print(f"Row {row_num}: A={cells.get('A', '')}, B={cells.get('B', '')}, C={cells.get('C', '')}")

# frame title이 있는 행 찾기
print("\n\nFrame title 행들:")
for row_num, cells in rows_data:
    a_val = cells.get('A', '')
    if a_val and a_val.startswith('[') and ']' in a_val:
        print(f"Row {row_num}: {a_val}")
        # 다음 몇 개 행도 출력
        idx = rows_data.index((row_num, cells))
        for j in range(1, min(6, len(rows_data) - idx)):
            if idx + j < len(rows_data):
                next_row = rows_data[idx + j]
                print(f"  -> Row {next_row[0]}: A={next_row[1].get('A', '')}, B={next_row[1].get('B', '')}, C={next_row[1].get('C', '')}")
