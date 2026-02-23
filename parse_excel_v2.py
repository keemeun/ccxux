#!/usr/bin/env python3
import xml.etree.ElementTree as ET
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

# 데이터 구조화
def structure_data(rows_data):
    groups = defaultdict(list)
    current_frame = None
    
    for row_num, cells in rows_data:
        a_val = cells.get('A', '').strip()
        b_val = cells.get('B', '').strip()
        c_val = cells.get('C', '').strip()
        
        # frame title 찾기 (대괄호로 시작)
        if a_val and a_val.startswith('[') and ']' in a_val:
            current_frame = a_val
            groups[current_frame] = []
        elif current_frame:
            # 빈 행이 아닌 경우만 추가
            if a_val or b_val or c_val:
                groups[current_frame].append({'A': a_val, 'B': b_val, 'C': c_val})
    
    return groups

# 마크다운 생성
def generate_markdown(groups):
    md_lines = []
    
    for frame_title in sorted(groups.keys()):
        md_lines.append(f"## {frame_title}\n")
        
        rows = groups[frame_title]
        current_case = None
        
        i = 0
        while i < len(rows):
            row = rows[i]
            a_val = row.get('A', '').strip()
            b_val = row.get('B', '').strip()
            c_val = row.get('C', '').strip()
            
            # title 필드인 경우
            if b_val == 'title':
                if current_case:
                    output_case(md_lines, current_case)
                    md_lines.append("")
                current_case = {'title': c_val, 'subTitle': '', 'buttons': []}
            
            # subTitle 또는 paragraphTop 필드
            elif b_val in ['subTitle', 'paragraphTop']:
                if current_case:
                    if c_val:
                        current_case['subTitle'] = c_val
                    elif a_val and a_val != 'subTitle':
                        current_case['subTitle'] = a_val
            
            # buttonLabel 필드
            elif b_val == 'buttonLabel':
                if current_case and c_val:
                    if c_val not in current_case['buttons']:
                        current_case['buttons'].append(c_val)
            
            # 일반 데이터 행 (title이 명시되지 않은 경우)
            elif a_val and not a_val.startswith('[') and a_val not in ['title', 'subTitle', 'buttonLabel', 'paragraphTop', 'textArea', 'input', 'text', 'layer', 'frame title', 'figma_text']:
                if not current_case:
                    current_case = {'title': '', 'subTitle': '', 'buttons': []}
                
                # title이 비어있으면 A열을 title로
                if not current_case['title']:
                    current_case['title'] = a_val
                
                # B열이 title/subTitle/buttonLabel이 아니면 subTitle로
                if b_val and b_val not in ['title', 'subTitle', 'buttonLabel', 'paragraphTop', 'textArea', 'input', 'text', 'layer', 'frame title']:
                    if not current_case['subTitle']:
                        current_case['subTitle'] = b_val
                    elif b_val not in current_case['subTitle']:
                        current_case['subTitle'] += ' ' + b_val
                
                # C열이 버튼 텍스트일 가능성
                if c_val and c_val not in ['title', 'subTitle', 'buttonLabel', 'paragraphTop', 'textArea', 'input', 'text', 'layer', 'frame title']:
                    # 일반적인 버튼 텍스트 패턴
                    if any(keyword in c_val for keyword in ['확인', '취소', '삭제', '거절', '변경', '하기', '닫기', '해제', '동의', '인증', '시작']):
                        if c_val not in current_case['buttons']:
                            current_case['buttons'].append(c_val)
            
            i += 1
        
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
    md_lines.append("")

if __name__ == '__main__':
    strings = parse_shared_strings()
    rows_data = parse_worksheet(strings)
    groups = structure_data(rows_data)
    markdown = generate_markdown(groups)
    print(markdown)
