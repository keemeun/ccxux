import styles from './CompanyTabs.module.css'

type BodyLine =
  | { type: 'item'; label: string; description: string }
  | { type: 'plain'; text: string }

function parseBodyLine(line: string): BodyLine | null {
  const t = line.trim()
  if (!t) return null
  if (t.startsWith('- ') && t.includes(': ')) {
    const rest = t.slice(2)
    const colonIdx = rest.indexOf(': ')
    const label = rest.slice(0, colonIdx)
    const description = rest.slice(colonIdx + 2)
    return { type: 'item', label, description }
  }
  return { type: 'plain', text: t }
}

interface ContentBodyWithBulletsProps {
  text: string
}

/** 글로벌 상세 가이드와 동일한 불릿 스타일로 본문 렌더 (라벨: 설명 또는 일반 줄) */
export function ContentBodyWithBullets({ text }: ContentBodyWithBulletsProps) {
  const lines = text
    .split('\n')
    .map(parseBodyLine)
    .filter((x): x is BodyLine => x !== null)

  return (
    <div className={styles.contentBlockBody}>
      {lines.map((line, j) =>
        line.type === 'item' ? (
          <div key={j} className={styles.bodyItem}>
            <span className={styles.bodyBullet}>•</span>
            <span className={styles.bodyItemContent}>
              <span className={styles.bodyItemLabel}>{line.label}:</span>
              <span className={styles.bodyItemDesc}>{line.description}</span>
            </span>
          </div>
        ) : line.text === 'Do:' || line.text === "Don't:" || line.text === 'Do' || line.text === "Don't" ? (
          <div key={j} className={styles.bodySubhead}>
            {line.text}
          </div>
        ) : /^\d+\.\s/.test(line.text.replace(/^-\s*/, '')) ? (
          <div key={j} className={styles.bodySubhead}>
            {line.text.replace(/^-\s*/, '')}
          </div>
        ) : (
          <div key={j} className={styles.bodyItem}>
            <span className={styles.bodyBullet}>•</span>
            <span className={styles.bodyItemContent}>{line.text}</span>
          </div>
        )
      )}
    </div>
  )
}
