import { useState, useRef, useEffect } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import type { CompanyCase } from '../types'
import styles from './CompanyTabs.module.css'

interface CompanyTabsProps {
  cases: CompanyCase[]
  /** 섹션별 슬라이딩 인디케이터 구분용 */
  sectionId?: number
}

export function CompanyTabs({ cases, sectionId = 0 }: CompanyTabsProps) {
  const [activeIndex, setActiveIndex] = useState(0)
  const tabListRef = useRef<HTMLDivElement>(null)
  const [indicatorStyle, setIndicatorStyle] = useState({ left: 0, width: 0 })

  useEffect(() => {
    const list = tabListRef.current
    if (!list) return
    const activeBtn = list.children[activeIndex] as HTMLElement
    const textSpan = activeBtn?.querySelector('[data-tab-text]') as HTMLElement
    if (activeBtn && textSpan) {
      const listRect = list.getBoundingClientRect()
      const spanRect = textSpan.getBoundingClientRect()
      setIndicatorStyle({
        left: spanRect.left - listRect.left,
        width: spanRect.width,
      })
    }
  }, [activeIndex, cases])

  if (!cases.length) return null

  const activeCase = cases[activeIndex]

  /** "1. 제목\n본문..." 형태의 텍스트를 제목+본문 블록 배열로 파싱 (번호 제목만 bold) */
  const parseContentBlocks = (text: string): { title: string; body: string }[] => {
    const blocks = text.trim().split(/\n(?=\d+\.\s)/)
    return blocks.map((block) => {
      const firstNewline = block.indexOf('\n')
      if (firstNewline === -1) return { title: block.trim(), body: '' }
      const title = block.slice(0, firstNewline).trim()
      const body = block.slice(firstNewline + 1).trim()
      return { title, body }
    })
  }

  /** 본문 한 줄: "라벨: 설명"이면 { label, description }, 아니면 plain 텍스트 */
  type BodyLine = { type: 'item'; label: string; description: string } | { type: 'plain'; text: string }
  const parseBodyLine = (line: string): BodyLine | null => {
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

  const blocks = activeCase?.content ? parseContentBlocks(activeCase.content) : []
  const hasNumberedTitles = blocks.length > 0 && blocks.some((b) => /^\d+\.\s/.test(b.title))

  return (
    <div className={styles.wrapper}>
      <div className={styles.tabList} ref={tabListRef}>
        {cases.map((c, i) => (
          <button
            key={c.company}
            type="button"
            className={`${styles.tab} ${i === activeIndex ? styles.tabActive : ''}`}
            onClick={() => setActiveIndex(i)}
          >
            <span data-tab-text>{c.company}</span>
          </button>
        ))}
        <motion.div
          className={styles.slidingIndicator}
          layoutId={`company-tab-indicator-${sectionId}`}
          initial={false}
          animate={{
            left: indicatorStyle.left,
            width: indicatorStyle.width,
          }}
          transition={{ type: 'spring', stiffness: 400, damping: 35 }}
        />
      </div>
      <div className={styles.panel}>
        <AnimatePresence mode="wait">
          <motion.div
            key={activeIndex}
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 0.2 }}
            className={styles.content}
          >
            {hasNumberedTitles
              ? blocks.map((b, i) => {
                  const bodyLines = b.body
                    ? b.body
                        .split('\n')
                        .map(parseBodyLine)
                        .filter((x): x is BodyLine => x !== null)
                    : []
                  return (
                    <div key={i} className={styles.contentBlock}>
                      <div className={styles.contentBlockTitle}>{b.title}</div>
                      {bodyLines.length > 0 ? (
                        <div className={styles.contentBlockBody}>
                          {bodyLines.map((line, j) =>
                            line.type === 'item' ? (
                              <div key={j} className={styles.bodyItem}>
                                <span className={styles.bodyBullet}>•</span>
                                <span className={styles.bodyItemContent}>
                                  <span className={styles.bodyItemLabel}>
                                    {line.label}:
                                  </span>
                                  <span className={styles.bodyItemDesc}>
                                    {line.description}
                                  </span>
                                </span>
                              </div>
                            ) : line.text === 'Do:' || line.text === "Don't:" || line.text === 'Do' || line.text === "Don't" ? (
                              <div key={j} className={styles.bodySubhead}>
                                {line.text}
                              </div>
                            ) : /^\s+/.test(line.text) ? (
                              <div key={j} className={styles.bodySubItem}>
                                {line.text.trim()}
                              </div>
                            ) : (
                              <div key={j} className={styles.bodyItem}>
                                <span className={styles.bodyBullet}>•</span>
                                <span className={styles.bodyItemContent}>
                                  {line.text}
                                </span>
                              </div>
                            )
                          )}
                        </div>
                      ) : null}
                    </div>
                  )
                })
              : (
                  <div className={styles.contentBlockBody}>
                    {activeCase?.content}
                  </div>
                )}
          </motion.div>
        </AnimatePresence>
      </div>
    </div>
  )
}
