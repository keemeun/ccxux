export interface CompanyCase {
  company: string
  content: string
}

export interface Principle {
  id: number
  title: string
  description: string
  cases: CompanyCase[]
}

/** 사이드바 메뉴 선택 시 본문 표시용 키 */
export type ContentKey =
  | 'purpose'
  | 'snackbar-status'
  | 'snackbar-global'
  | 'snackbar-principle'
  | 'bottomsheet-status'
  | 'bottomsheet-global'
  | 'bottomsheet-principle'
  | 'dialog-status'
  | 'dialog-global'
  | 'dialog-principle'
  | 'appendix'

export interface NavSubItem {
  key: ContentKey
  label: string
}

export interface NavItem {
  key?: ContentKey
  label: string
  children?: NavSubItem[]
}
