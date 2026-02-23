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
  table?: ContentTableRow[]
  table2Col?: ContentTableRow2Col[]
  tabbedCases?: CompanyCase[]
}

/** 섹션 단위 콘텐츠가 있는 메뉴만 정의. 없으면 contentByKey 사용 */
export const contentSectionsByKey: Partial<Record<ContentKey, ContentSection[]>> = {
  'snackbar-status': [
    {
      title: '정의',
      body: `사용자의 현재 작업 흐름을 방해하지 않으면서 작업 결과 또는 현재 상태를 짧게 전달하는 피드백 UI`,
    },
    {
      title: '우리는 어떻게 사용하나요? (실제 데이터 기반 현황 요약)',
      body: `사용자의 작업을 방해하지 않으면서
결과에 대한 피드백, 가벼운 경고를 주는 용도
사례들은 이 목적에 충실한 편이나,
일부 치명적 오류나 복잡한 안내까지 스낵바로 처리되고 있는 지점이 발견됨`,
    },
    {
      title: '스낵바 분류',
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
  'snackbar-global': [
    {
      title: '글로벌 공통 기준',
      body: `사용자 행동 결과를 흐름을 끊지 않고 즉시 알려주되, 1~2줄 이내의 간결한 메시지와 최대 1개의 복구용 액션만 제공하는 일시적 피드백 컴포넌트`,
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
      tabbedCases: snackbarGlobalTabbedCases,
    },
  ],
}

/** 메뉴별 상세 텍스트 (현황·원칙·목적·Appendix). 글로벌 기준 탭은 원칙 목록(일관성·피드백 등)을 표시합니다. */
export const contentByKey: Record<Exclude<ContentKey, 'snackbar-global' | 'bottomsheet-global' | 'dialog-global'>, string> = {
  purpose: `UX 공통 원칙 가이드는 서비스 전반에서 일관된 경험을 제공하기 위한 목적을 담고 있습니다.
사용자 인터페이스(스낵바, 바텀시트, 다이얼로그 등)에 공통으로 적용할 원칙을 정의하고, 현황·글로벌 기준·원칙을 한곳에서 참고할 수 있도록 구성했습니다.`,

  'snackbar-status': ``,

  'snackbar-principle': `Material Design 3, Apple HIG, Nielsen Norman Group 등에서 권장하는 스낵바/토스트 패턴을 참고했습니다. 단일 라인 메시지, 자동 소거 시간(3~5초), 액션 버튼 선택 제공 등이 공통 권장사항입니다.`,

  'bottomsheet-status': `바텀시트의 현재 적용 현황입니다. 모바일에서 하단에서 올라오는 패널 형태로 추가 옵션, 상세 내용, 폼 입력 등에 활용됩니다.`,

  'bottomsheet-principle': `글로벌 가이드에서는 바텀시트를 드래그 제스처로 닫기, 배경 딤드 처리, 세로 스크롤 가능 높이 제한 등을 권장합니다.`,

  'dialog-status': `다이얼로그(모달)의 현재 적용 현황입니다. 확인이 필요한 알림, 선택 유도, 중요 폼 등에 사용되며 포커스를 콘텐츠로 제한합니다.`,

  'dialog-principle': `WAI-ARIA 모달 패턴, 포커스 트랩, ESC 키로 닫기, 역할(role)과 라벨 제공이 글로벌 기준에서 공통으로 강조됩니다.`,

  appendix: `Appendix에는 용어 정의, 참고 문서 링크, 변경 이력 등을 두었습니다. 스낵바·바텀시트·다이얼로그 관련 추가 자료가 필요할 때 참고할 수 있습니다.`,
}
