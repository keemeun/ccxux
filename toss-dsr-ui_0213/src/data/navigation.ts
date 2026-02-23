import type { NavItem } from '../types'

export const navItems: NavItem[] = [
  {
    key: 'purpose',
    label: '목적',
  },
  {
    label: '스낵바',
    children: [
      { key: 'snackbar-status', label: '현황' },
      { key: 'snackbar-global', label: '글로벌 기준' },
      { key: 'snackbar-principle', label: '원칙' },
    ],
  },
  {
    label: '바텀시트',
    children: [
      { key: 'bottomsheet-status', label: '현황' },
      { key: 'bottomsheet-global', label: '글로벌 기준' },
      { key: 'bottomsheet-principle', label: '원칙' },
    ],
  },
  {
    label: '다이얼로그',
    children: [
      { key: 'dialog-status', label: '현황' },
      { key: 'dialog-global', label: '글로벌 기준' },
      { key: 'dialog-principle', label: '원칙' },
    ],
  },
  {
    key: 'appendix',
    label: 'Appendix',
  },
]
