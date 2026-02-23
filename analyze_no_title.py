#!/usr/bin/env python3
"""
타이틀 유무가 '없음'인 BottomSheet들을 분석하는 스크립트
"""
import re

def analyze_bottomsheet(md_file):
    with open(md_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 각 BottomSheet 섹션 추출
    sections = re.split(r'^## ', content, flags=re.MULTILINE)
    
    no_title_sheets = []
    
    for section in sections[1:]:  # 첫 번째는 빈 문자열
        lines = section.split('\n')
        if not lines:
            continue
        
        # BottomSheet 이름 추출
        sheet_name = lines[0].strip()
        
        # 타이틀 유무 확인
        has_title = False
        title_text = ''
        body_text = ''
        
        for i, line in enumerate(lines):
            if '타이틀 유무:' in line:
                if '없음' in line:
                    has_title = False
                elif '있음' in line:
                    has_title = True
            elif '타이틀 텍스트:' in line:
                title_text = line.split(':', 1)[1].strip() if ':' in line else ''
            elif '본문 텍스트:' in line:
                body_text = line.split(':', 1)[1].strip() if ':' in line else ''
        
        if not has_title:
            no_title_sheets.append({
                'name': sheet_name,
                'title_text': title_text,
                'body_text': body_text
            })
    
    return no_title_sheets

def check_title_role(body_text):
    """본문 첫 줄이 타이틀 역할을 하는지 확인"""
    if not body_text:
        return False
    
    # placeholder 확인
    has_placeholder = check_placeholder(body_text)
    
    # placeholder를 제거한 실제 내용 확인
    cleaned_body = body_text
    if has_placeholder:
        for placeholder in ['서브 타이틀이 들어갈 수 있습니다호', '대한민국의 주권은 국민에게 있고 국민은 그 대표자나 국민투표에 의하여 주권을 행사한다', '사카모토데이즈 재미있습니다']:
            cleaned_body = cleaned_body.replace(placeholder, '').strip()
    
    # 실제 내용이 없으면 타이틀 역할을 하지 않음
    if not cleaned_body or len(cleaned_body) < 5:
        return False
    
    # 첫 문장 추출
    first_sentence = get_first_sentence(cleaned_body)
    
    # placeholder 문구로 시작하면 타이틀이 아님
    if '서브 타이틀' in first_sentence or '대한민국의 주권' in first_sentence or '사카모토데이즈' in first_sentence:
        return False
    
    # 너무 길면 타이틀이 아님 (50자 이상)
    if len(first_sentence) > 50:
        return False
    
    # 너무 짧으면 타이틀이 아님 (5자 미만)
    if len(first_sentence) < 5:
        return False
    
    # 카테고리 같은 구조화된 데이터는 타이틀이 아님
    if '카테고리' in first_sentence and '>' in first_sentence:
        return False
    
    # 숫자나 특수문자로만 구성된 경우는 타이틀이 아님
    if re.match(r'^[\d\s\>\-\+]+$', first_sentence):
        return False
    
    # 타이틀처럼 보이는 패턴들
    title_indicators = [
        '해주세요', '해주시기 바랍니다', '확인해', '확인', '주세요',
        '입니다', '입니다.', '입력', '선택', '안내'
    ]
    
    # 타이틀 지시어가 포함되어 있고 적절한 길이면 타이틀 가능성
    for indicator in title_indicators:
        if indicator in first_sentence:
            return True
    
    # 짧고 명확한 문장이면 타이틀 가능성
    if 10 <= len(first_sentence) <= 40:
        # 물음표나 느낌표로 끝나면 타이틀 가능성 높음
        if first_sentence.endswith('?') or first_sentence.endswith('!'):
            return True
    
    return False

def check_placeholder(body_text):
    """placeholder 문구가 있는지 확인"""
    if not body_text:
        return False
    
    placeholder_patterns = [
        '서브 타이틀',
        '서브 타이틀이 들어갈 수 있습니다',
        '대한민국의 주권은 국민에게 있고',
        'text (Washed)',
        '사카모토데이즈 재미있습니다',
    ]
    
    for pattern in placeholder_patterns:
        if pattern in body_text:
            return True
    
    return False

def get_first_sentence(body_text):
    """본문의 첫 문장을 추출"""
    if not body_text:
        return ''
    
    # 첫 100자에서 첫 문장 추출
    first_part = body_text[:100]
    
    # 마침표, 물음표, 느낌표로 분리
    sentences = re.split(r'[\.\?\!]\s+', first_part)
    if sentences:
        return sentences[0].strip()
    
    # 문장 구분자가 없으면 첫 50자
    return body_text[:50].strip()

def judge_item(item):
    """각 항목에 대해 판정"""
    body = item['body_text']
    
    # placeholder 확인
    has_placeholder = check_placeholder(body)
    
    # placeholder를 제거한 실제 내용 확인
    cleaned_body = body
    if has_placeholder:
        for placeholder in ['서브 타이틀이 들어갈 수 있습니다호', '대한민국의 주권은 국민에게 있고 국민은 그 대표자나 국민투표에 의하여 주권을 행사한다', '사카모토데이즈 재미있습니다']:
            cleaned_body = cleaned_body.replace(placeholder, '').strip()
    
    # 실제 내용이 있는지 확인
    has_real_content = bool(cleaned_body and len(cleaned_body) > 10)
    
    # 본문 첫 줄이 타이틀 역할을 할 수 있는지 확인
    first_line_is_title = check_title_role(body)
    
    # 판정 로직
    if has_placeholder:
        if has_real_content:
            # placeholder가 있지만 실제 내용도 있음
            if first_line_is_title:
                return "타이틀 누락 의심"
            else:
                return "데이터 애매"
        else:
            # placeholder만 있고 실제 내용이 없음
            return "데이터 애매"
    else:
        # placeholder가 없음
        if first_line_is_title:
            return "타이틀 누락 의심"
        else:
            # 실제로 타이틀이 없는 것으로 보임
            return "진짜 타이틀 없음"

def main():
    md_file = '/Users/user/Desktop/dummy/bottomsheet.md'
    no_title_sheets = analyze_bottomsheet(md_file)
    
    print(f"총 {len(no_title_sheets)}개의 '타이틀 유무: 없음' BottomSheet 발견\n")
    print("=" * 80)
    
    results = []
    
    for item in no_title_sheets:
        has_placeholder = check_placeholder(item['body_text'])
        first_line_is_title = check_title_role(item['body_text'])
        judgment = judge_item(item)
        
        # 본문 첫 줄 추출
        first_line = item['body_text'][:80] + ('...' if len(item['body_text']) > 80 else '')
        
        results.append({
            'name': item['name'],
            'first_line': first_line,
            'has_placeholder': has_placeholder,
            'first_line_is_title': first_line_is_title,
            'judgment': judgment
        })
    
    # 결과 출력
    for i, result in enumerate(results, 1):
        print(f"\n[{i}] {result['name']}")
        print(f"    본문 첫 줄: {result['first_line']}")
        print(f"    (1) 본문 첫 줄이 타이틀 역할: {'예' if result['first_line_is_title'] else '아니오'}")
        print(f"    (2) placeholder 문구 포함: {'예' if result['has_placeholder'] else '아니오'}")
        print(f"    판정: {result['judgment']}")
    
    # 요약
    print("\n" + "=" * 80)
    print("\n[요약]")
    judgment_counts = {}
    for result in results:
        judgment = result['judgment']
        judgment_counts[judgment] = judgment_counts.get(judgment, 0) + 1
    
    for judgment, count in sorted(judgment_counts.items()):
        print(f"  {judgment}: {count}개")
    
    # 상세 리스트
    print("\n[상세 리스트]")
    print("\n## 타이틀 누락 의심")
    for result in results:
        if result['judgment'] == '타이틀 누락 의심':
            print(f"- {result['name']}")
    
    print("\n## 진짜 타이틀 없음")
    for result in results:
        if result['judgment'] == '진짜 타이틀 없음':
            print(f"- {result['name']}")
    
    print("\n## 데이터 애매")
    for result in results:
        if result['judgment'] == '데이터 애매':
            print(f"- {result['name']}")

if __name__ == '__main__':
    main()
