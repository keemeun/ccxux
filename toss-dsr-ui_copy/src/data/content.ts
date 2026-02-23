import type { ContentKey } from '../types'
import type { CompanyCase } from '../types'
import { snackbarGlobalTabbedCases } from './snackbarGlobalTabbed'

/** 표 한 행 (분류·특징·참고) */
export interface ContentTableRow {
  분류: string
  특징: string
  참고: string
}

/** 표 한 행 (분류·특징 2열) */
export interface ContentTableRow2Col {
  분류: string
  특징: string
}

/** 제목+본문 또는 제목+표 또는 탭(기업별 적용 사례) 섹션 */
export interface ContentSection {
  title: string
  body?: string
  /** true이면 본문을 글로벌 상세 가이드와 동일한 불릿 스타일로 렌더 */
  bulletBody?: boolean
  table?: ContentTableRow[]
  table2Col?: ContentTableRow2Col[]
  /** 기업별 탭 콘텐츠 (CompanyTabs와 동일 구조) */
  tabbedCases?: CompanyCase[]
}

/** 섹션 단위 콘텐츠가 있는 메뉴만 정의. 없으면 contentByKey 사용 */
export const contentSectionsByKey: Partial<Record<ContentKey, ContentSection[]>> = {
  'snackbar-status': [
    {
      title: '정의',
      body: `사용자의
현재 작업 흐름을 방해하지 않으면서 작업 결과 또는 현재 상태를 짧게 전달하는 피드백 UI`,
    },
    {
      title: '현황 요약',
      body: `사용자의 작업을 방해하지 않으면서
결과에 대한 피드백, 가벼운 경고를 주는 용도
사례들은 이 목적에 충실한 편이나,
일부 치명적 오류나 복잡한 안내까지 스낵바로 처리되고 있는 지점이 발견됨`,
    },
    {
      title: '실제 사용 패턴 기반 구조화',
      table: [
        {
          분류: '피드백형',
          특징: '(액션 직후 하단 노출) 사용자 액션에 대한 결과 알림',
          참고: '가장 표준적인 사용 방식',
        },
        {
          분류: '경고 및 제한',
          특징: '시스템 정책상 안 되는 이유 즉각 안내',
          참고: '다이얼로그보다 가벼운 경고 필요 시',
        },
        {
          분류: '정보 안내형',
          특징: '정보 전달과 함께 추가 액션(도움말)을 제안',
          참고: '임시 텍스트',
        },
        {
          분류: '시스템 오류 대응',
          특징: '문제 발생 알림 및 다시 시도 액션 유도',
          참고: '문제 발생 알림 및 다시 시도 액션 유도',
        },
      ],
    },
  ],
  'bottomsheet-status': [
    {
      title: '정의',
      body: `화면 하단에서 올라오는 오버레이 패널
사용자가 현재 화면에서 벗어나지 않고,
지금 하는 작업과 관련된 정보를 확인하거나 간단한 선택을 할 수 있도록 도움`,
    },
    {
      title: 'Core Principles',
      bulletBody: true,
      body: `- 맥락 유지 (또는 흐름 보존) : 페이지를 이동하지 않고 하단 레이어를 활용해 기존 작업 흐름을 보존합니다.
- 안전 장치 (또는 의도적 마찰) : 실수를 하면 안 되는 지점에서 의도적인 마찰(Friction)을 제공하여 리스크를 방지합니다.
- 실행 유도 (또는 실행 가능성) : 단순히 정보를 나열하는 것에 그치지 않고, 수정이나 확인 등 다음 행동으로 연결되는 명확한 가이드를 제공합니다.`,
    },
  ],
  'snackbar-global': [
    {
      title: '글로벌 가이드라인 공통 기준',
      body: `사용자 행동 결과를 흐름을 끊지 않고 즉시 알려주되, 1~2줄 이내의 간결한 메시지와 최대 1개의 복구용 액션만 제공하는 일시적 피드백 컴포넌트`,
    },
    {
      title: '핵심 원칙 3가지',
      body: `1. Snackbar는 사용 흐름을 차단하지 않고, 작업 결과 또는 즉시 상태를 짧게 전달할 때 사용한다.
2. Snackbar는 추가 설명 없이 이해 가능한 저위험 안내와 선택적 보조 액션(재시도, 도움말 등)에만 사용한다.
3. 정책 제재, 강한 제한, 반드시 인지가 필요한 안내는 Snackbar가 아닌 Dialog 또는 Modal UI를 사용한다.`,
    },
    {
      title: '글로벌 가이드라인 요약',
      table2Col: [
        {
          분류: 'Google',
          특징: '화면 하단에 표시, 프로세스에 대한 간결한 피드백을 제공하는 요소 (오리지널 표준)',
        },
        {
          분류: 'eBay',
          특징: '사용자가 수행한 작업에 대해 즉각적이고 가벼운 피드백을 제공하는 요소',
        },
        {
          분류: 'Uber',
          특징: "사용자의 행동 후에 나타나는 일시적인 피드백 메시지",
        },
        {
          분류: 'Apple',
          특징: '애플은 스낵바 공식 개념 X (이와 유사한 역할을 하는 요소들을 다른 방식으로 가이드)',
        },
      ],
    },
    {
      title: '기업별 상세 가이드',
      body: `신뢰 가능한 글로벌 디자인 시스템을 선별해, 공통 합의된 결정 기준을 참고하고자 합니다.`,
      tabbedCases: snackbarGlobalTabbedCases,
    },
  ],
  'snackbar-principle': [
    {
      title: '사용 목적 및 위계',
      body: `사용자의 작업 흐름을 방해하지 않으면서, 액션에 대한 가벼운 피드백이나 일시적인 상태를 알리는 컴포넌트`,
    },
    {
      title: '핵심 원칙',
      bulletBody: true,
      body: `- 휘발성 : 짧은 시간 내에 자동으로 소멸되어야 합니다.
- 비방해성 : 사용자가 수행 중인 태스크를 중단시키지 않습니다.
- 보조성 : 명시적 확인(확인/취소)이 필요한 중대 사안은 다이얼로그에 양보합니다.`,
    },
    {
      title: '상세 설계 원칙',
      bulletBody: true,
      body: `- 1. 레이아웃 및 위치
- 우선순위 : 화면 최상위 레이어에 위치
- 간섭 방지 : 하단 고정 버튼(CTA)이 있는 경우, 버튼 위쪽으로 약 16dp 여백을 두고 배치하여 오클릭 방지
- 2. 노출 시간
- 단순 피드백: 3~4초 (예 : 차단 해제 완료)
- 액션 포함 (도움말/재시도): 7초 이상 (인지 및 클릭 시간 확보)
- 3. 인터랙션
스낵바 내 버튼은 단일 텍스트 액션만 허용합니다. (예: 도움말, 다시 시도)`,
    },
    {
      title: '[참고] 스낵바 vs 다이얼로그/바텀시트',
      body: `상황에 맞는 컴포넌트를 선택하여 사용자 경험의 일관성을 유지합니다.`,
      table: [
        {
          분류: 'Snackbar',
          특징: '탐색 흐름의 연속성이 중요한 경우',
          참고: '카테고리 선택 안내, 단순 상태 변경(성공), 가벼운 제약(사진 개수 등)',
        },
        {
          분류: 'Dialog',
          특징: '데이터 손실 위험 및 복구가 필수인 경우',
          참고: '업로드 오류, 데이터 로딩 실패, 시스템 장애 (사용자의 \'재시도\' 액션 보장)',
        },
        {
          분류: 'BottomSheet',
          특징: '추가 설명 및 학습이 필요한 경우',
          참고: '정책 위반 사유 등 상세 정보 제공 시',
        },
      ],
    },
  ],
}

/** 메뉴별 상세 텍스트 (현황·원칙·목적·Appendix). 글로벌 기준 탭은 원칙 목록(일관성·피드백 등)을 표시합니다. */
export const contentByKey: Record<Exclude<ContentKey, 'snackbar-global' | 'bottomsheet-global' | 'dialog-global'>, string> = {
  purpose: `UX 공통 원칙 가이드는 서비스 전반에서 일관된 경험을 제공하기 위한 목적을 담고 있습니다.
사용자 인터페이스(스낵바, 바텀시트, 다이얼로그 등)에 공통으로 적용할 원칙을 정의하고, 현황·글로벌 기준·원칙을 한곳에서 참고할 수 있도록 구성했습니다.

* 본 문서는 일부 AI 분석을 포함하고 있으며, 지속적인 검증과 업데이트가 필요한 참고 기준입니다.`,

  'snackbar-status': ``, /* 스낵바 현황은 contentSectionsByKey 사용 */

  'snackbar-principle': `Material Design 3, Apple HIG, Nielsen Norman Group 등에서 권장하는 스낵바/토스트 패턴을 참고했습니다. 단일 라인 메시지, 자동 소거 시간(3~5초), 액션 버튼 선택 제공 등이 공통 권장사항입니다.`,

  'bottomsheet-status': ``,

  'bottomsheet-principle': `글로벌 가이드에서는 바텀시트를 드래그 제스처로 닫기, 배경 딤드 처리, 세로 스크롤 가능 높이 제한 등을 권장합니다.`,

  'dialog-status': `다이얼로그(모달)의 현재 적용 현황입니다. 확인이 필요한 알림, 선택 유도, 중요 폼 등에 사용되며 포커스를 콘텐츠로 제한합니다.`,

  'dialog-principle': `WAI-ARIA 모달 패턴, 포커스 트랩, ESC 키로 닫기, 역할(role)과 라벨 제공이 글로벌 기준에서 공통으로 강조됩니다.`,

  appendix: `Appendix에는 용어 정의, 참고 문서 링크, 변경 이력 등을 두었습니다. 스낵바·바텀시트·다이얼로그 관련 추가 자료가 필요할 때 참고할 수 있습니다.`,
}
