#!/usr/bin/env python3
"""
dialog.xlsx 파일을 읽어서 Markdown 형식으로 변환하는 스크립트
"""
import xml.etree.ElementTree as ET
from collections import defaultdict

def parse_shared_strings():
    """sharedStrings.xml에서 공유 문자열 추출"""
    tree = ET.parse('excel_temp_dialog/xl/sharedStrings.xml')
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
    tree = ET.parse('excel_temp_dialog/xl/worksheets/sheet1.xml')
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
    """행 데이터를 Dialog별로 그룹화"""
    groups = defaultdict(list)
    current_dialog = None
    
    for row_num, cells in rows_data:
        a_val = cells.get('A', '').strip()
        b_val = cells.get('B', '').strip()
        c_val = cells.get('C', '').strip()
        
        # 헤더 행 건너뛰기
        if row_num == 1:
            continue
        
        # Dialog 이름 찾기 (A열에 대괄호로 시작)
        if a_val and a_val.startswith('[') and ']' in a_val:
            current_dialog = a_val
        
        # 현재 Dialog에 데이터 추가
        if current_dialog:
            groups[current_dialog].append({'A': a_val, 'B': b_val, 'C': c_val, 'row': row_num})
    
    return groups

def extract_dialog_info(rows):
    """Dialog의 정보를 추출"""
    info = {
        'title': '',
        'body': '',
        'primary_button': ''
    }
    
    body_parts = []
    button_labels = []
    
    for row in rows:
        a_val = row.get('A', '').strip()
        b_val = row.get('B', '').strip()
        c_val = row.get('C', '').strip()
        
        # Dialog 이름 자체 행은 건너뛰기
        if a_val and a_val.startswith('[') and ']' in a_val and b_val in ['layer', 'figma_text', 'frame', 'group']:
            continue
        
        # 타이틀 추출
        if b_val == 'title':
            if c_val:
                info['title'] = c_val
        
        # 본문 텍스트 추출 (body, subTitle)
        if b_val in ['body', 'subTitle']:
            if c_val:
                body_parts.append(c_val)
        
        # 버튼 텍스트 추출 (첫 번째가 Primary)
        if b_val == 'buttonLabel':
            if c_val:
                button_labels.append(c_val)
    
    # 본문 텍스트 합치기
    if body_parts:
        info['body'] = ' '.join(body_parts)
    
    # Primary 버튼 (첫 번째 버튼)
    if button_labels:
        info['primary_button'] = button_labels[0]
    
    return info

def generate_markdown(groups):
    """Dialog 정보를 Markdown 형식으로 변환"""
    md_lines = []
    
    for dialog_name in sorted(groups.keys()):
        # 섹션 헤더
        md_lines.append(f"## {dialog_name}\n")
        
        # Dialog 정보 추출
        rows = groups[dialog_name]
        info = extract_dialog_info(rows)
        
        # Title (있으면만)
        if info['title']:
            md_lines.append(f"- Title:")
            md_lines.append(f"  {info['title']}")
            md_lines.append("")
        
        # Body (있으면만)
        if info['body']:
            md_lines.append(f"- Body:")
            md_lines.append(f"  {info['body']}")
            md_lines.append("")
        
        # Actions: Primary (있으면만)
        if info['primary_button']:
            md_lines.append(f"- Actions:")
            md_lines.append(f"  - Primary: {info['primary_button']}")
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
