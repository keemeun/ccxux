#!/usr/bin/env python3
"""
snackbar.xlsx 파일을 읽어서 Markdown 형식으로 변환하는 스크립트
"""
import xml.etree.ElementTree as ET
from collections import defaultdict

def parse_shared_strings():
    """sharedStrings.xml에서 공유 문자열 추출"""
    tree = ET.parse('excel_temp_snackbar/xl/sharedStrings.xml')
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
    """worksheet XML에서 행 데이터 추출"""
    tree = ET.parse('excel_temp_snackbar/xl/worksheets/sheet1.xml')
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
    """행 데이터를 Snackbar별로 그룹화"""
    groups = defaultdict(list)
    current_snackbar = None
    
    for row_num, cells in rows_data:
        a_val = cells.get('A', '').strip()
        b_val = cells.get('B', '').strip()
        c_val = cells.get('C', '').strip()
        d_val = cells.get('D', '').strip()
        
        # 헤더 행 건너뛰기
        if row_num == 1:
            continue
        
        # Snackbar 이름 찾기 (A열에 대괄호로 시작)
        if a_val and a_val.startswith('[') and ']' in a_val:
            current_snackbar = a_val
        
        # 현재 Snackbar에 데이터 추가
        if current_snackbar:
            groups[current_snackbar].append({
                'A': a_val, 
                'B': b_val, 
                'C': c_val, 
                'D': d_val, 
                'row': row_num
            })
    
    return groups

def extract_snackbar_info(rows):
    """Snackbar의 정보를 추출"""
    info = {
        'usage_context': '',
        'message': '',
        'action': ''
    }
    
    for row in rows:
        a_val = row.get('A', '').strip()
        b_val = row.get('B', '').strip()
        c_val = row.get('C', '').strip()
        d_val = row.get('D', '').strip()
        
        # Snackbar 이름 자체 행은 건너뛰기
        if a_val and a_val.startswith('[') and ']' in a_val and c_val in ['Screen', 'Component']:
            continue
        
        # 사용 맥락 추출 (B열)
        if b_val and b_val != 'Usage context':
            if not info['usage_context']:
                info['usage_context'] = b_val
        
        # Message 추출 (C열이 Message이고 D열에 텍스트가 있는 경우)
        if c_val == 'Message' and d_val:
            info['message'] = d_val
        
        # Action 추출 (C열이 Action이고 D열에 텍스트가 있는 경우)
        if c_val == 'Action' and d_val:
            info['action'] = d_val
    
    return info

def generate_markdown(groups):
    """Snackbar 정보를 Markdown 형식으로 변환"""
    md_lines = []
    
    for snackbar_name in sorted(groups.keys()):
        # 섹션 헤더
        md_lines.append(f"## {snackbar_name}\n")
        
        # Snackbar 정보 추출
        rows = groups[snackbar_name]
        info = extract_snackbar_info(rows)
        
        # 사용 맥락 (있으면만)
        if info['usage_context']:
            md_lines.append(f"- 사용 맥락:")
            md_lines.append(f"  {info['usage_context']}")
            md_lines.append("")
        
        # Message (있으면만)
        if info['message']:
            md_lines.append(f"- Message:")
            md_lines.append(f"  {info['message']}")
            md_lines.append("")
        
        # Action (있으면만)
        if info['action']:
            md_lines.append(f"- Action:")
            md_lines.append(f"  {info['action']}")
            md_lines.append("")
        
        md_lines.append("")  # 빈 줄
    
    return '\n'.join(md_lines)

if __name__ == '__main__':
    # 공유 문자열 파싱
    strings = parse_shared_strings()
    
    # 워크시트 파싱
    rows_data = parse_worksheet(strings)
    
    # 데이터 구조화
    groups = structure_data(rows_data)
    
    # Markdown 생성
    markdown = generate_markdown(groups)
    
    # 출력
    print(markdown)
