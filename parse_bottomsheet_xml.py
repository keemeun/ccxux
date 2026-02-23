#!/usr/bin/env python3
"""
bottomsheet.xlsx 파일을 XML로 읽어서 Markdown 형식으로 변환하는 스크립트
"""
import xml.etree.ElementTree as ET
from collections import defaultdict

def parse_shared_strings():
    """sharedStrings.xml에서 공유 문자열 추출"""
    tree = ET.parse('excel_temp_bottomsheet/xl/sharedStrings.xml')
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
    tree = ET.parse('excel_temp_bottomsheet/xl/worksheets/sheet1.xml')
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
    """행 데이터를 BottomSheet별로 그룹화"""
    groups = defaultdict(list)
    current_frame = None
    
    for row_num, cells in rows_data:
        a_val = cells.get('A', '').strip()
        b_val = cells.get('B', '').strip()
        c_val = cells.get('C', '').strip()
        
        # 헤더 행 건너뛰기
        if row_num == 1:
            continue
        
        # frame title 찾기 (A열에 대괄호로 시작)
        if a_val and a_val.startswith('[') and ']' in a_val:
            current_frame = a_val
        
        # 현재 frame에 데이터 추가
        if current_frame:
            groups[current_frame].append({'A': a_val, 'B': b_val, 'C': c_val, 'row': row_num})
    
    return groups

def extract_bottomsheet_info(rows):
    """BottomSheet의 정보를 추출"""
    info = {
        'context': '',
        'has_title': False,
        'title_text': '',
        'body_text': '',
        'has_button': False,
        'button_text': '',
        'additional_info': ''
    }
    
    body_parts = []
    button_labels = []
    additional_parts = []
    
    for row in rows:
        a_val = row.get('A', '').strip()
        b_val = row.get('B', '').strip()
        c_val = row.get('C', '').strip()
        
        # frame title 자체 행은 건너뛰기 (A열에 frame title이 있고 B열이 헤더 필드인 경우만)
        if a_val and a_val.startswith('[') and ']' in a_val and b_val in ['layer_name', 'figma_text', 'frame', 'group']:
            continue
        
        # 타이틀 추출 (title 필드의 C열 값이 "타이틀"이 아닌 실제 텍스트인 경우)
        if b_val == 'title':
            if c_val and c_val != '타이틀':
                info['has_title'] = True
                info['title_text'] = c_val
        
        # 본문 텍스트 추출 (body, text, 1line, subtitle 등)
        if b_val in ['body', 'text', '1line', 'subtitle']:
            if c_val:
                body_parts.append(c_val)
        
        # 버튼 텍스트 추출
        if b_val == 'buttonLabel':
            if c_val:
                if c_val not in button_labels:  # 중복 제거
                    button_labels.append(c_val)
                info['has_button'] = True
    
    # 본문 텍스트 합치기
    if body_parts:
        info['body_text'] = ' '.join(body_parts)
    
    # 버튼 텍스트 합치기
    if button_labels:
        info['button_text'] = ', '.join(button_labels)
    
    # 보조 설명 / 주의 문구는 현재 구조에서 별도로 식별하기 어려우므로 빈 값으로 처리
    # 필요시 추가 필드로 식별 가능
    
    return info

def generate_markdown(groups):
    """BottomSheet 정보를 Markdown 형식으로 변환"""
    md_lines = []
    
    for frame_title in sorted(groups.keys()):
        # 섹션 헤더
        md_lines.append(f"## {frame_title}\n")
        
        # BottomSheet 정보 추출
        rows = groups[frame_title]
        info = extract_bottomsheet_info(rows)
        
        # 사용 맥락
        md_lines.append(f"- 사용 맥락: {info['context']}")
        
        # 타이틀 유무
        md_lines.append(f"- 타이틀 유무: {'있음' if info['has_title'] else '없음'}")
        
        # 타이틀 텍스트
        md_lines.append(f"- 타이틀 텍스트: {info['title_text']}")
        
        # 본문 텍스트
        md_lines.append(f"- 본문 텍스트: {info['body_text']}")
        
        # 버튼 유무
        md_lines.append(f"- 버튼 유무: {'있음' if info['has_button'] else '없음'}")
        
        # 버튼 텍스트
        md_lines.append(f"- 버튼 텍스트: {info['button_text']}")
        
        # 보조 설명 / 주의 문구
        md_lines.append(f"- 보조 설명 / 주의 문구(있다면): {info['additional_info']}")
        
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
