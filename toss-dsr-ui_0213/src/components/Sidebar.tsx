import type { ContentKey } from '../types'
import { navItems } from '../data/navigation'
import styles from './Sidebar.module.css'

interface SidebarProps {
  selectedKey: ContentKey | null
  onSelect: (key: ContentKey) => void
}

export function Sidebar({ selectedKey, onSelect }: SidebarProps) {
  return (
    <nav className={styles.sidebar} aria-label="UX 공통 원칙 메뉴">
      <ul className={styles.list}>
        {navItems.map((item) => (
          <li key={item.label} className={styles.listItem}>
            {item.children ? (
              <>
                <span className={styles.groupLabel}>{item.label}</span>
                <ul className={styles.sublist}>
                  {item.children.map((sub) => (
                    <li key={sub.key}>
                      <button
                        type="button"
                        className={`${styles.item} ${styles.subItem} ${selectedKey === sub.key ? styles.itemActive : ''}`}
                        onClick={() => onSelect(sub.key)}
                      >
                        {sub.label}
                      </button>
                    </li>
                  ))}
                </ul>
              </>
            ) : (
              <button
                type="button"
                className={`${styles.item} ${selectedKey === item.key ? styles.itemActive : ''}`}
                onClick={() => item.key != null && onSelect(item.key)}
              >
                {item.label}
              </button>
            )}
          </li>
        ))}
      </ul>
    </nav>
  )
}
