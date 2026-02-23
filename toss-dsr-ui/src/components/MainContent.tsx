import { motion, AnimatePresence } from 'framer-motion'
import { principlesData } from '../data/principles'
import { contentByKey, contentSectionsByKey } from '../data/content'
import type { ContentKey } from '../types'
import { PrincipleSection } from './PrincipleSection'
import { CompanyTabs } from './CompanyTabs'
import { ContentBodyWithBullets } from './ContentBodyWithBullets'
import styles from './MainContent.module.css'

const contentTransition = {
  initial: { opacity: 0, y: 8 },
  animate: { opacity: 1, y: 0 },
  exit: { opacity: 0, y: -6 },
  transition: { duration: 0.18, ease: [0.25, 0.1, 0.25, 1] },
}

interface MainContentProps {
  selectedKey: ContentKey | null
}

/** 글로벌 기준 탭: 일관성 · 피드백 · 단순성 · 접근성 등 원칙 목록 표시 */
const GLOBAL_KEYS: ContentKey[] = [
  'snackbar-global',
  'bottomsheet-global',
  'dialog-global',
]

export function MainContent({ selectedKey }: MainContentProps) {
  if (!selectedKey) {
    return (
      <div className={styles.card}>
        <AnimatePresence mode="wait">
          <motion.div key="none" {...contentTransition}>
            <p className={styles.placeholder}>
              왼쪽 메뉴에서 항목을 선택해 주세요.
            </p>
          </motion.div>
        </AnimatePresence>
      </div>
    )
  }

  const sections = contentSectionsByKey[selectedKey]
  if (sections?.length) {
    return (
      <div className={styles.card}>
        <AnimatePresence mode="wait">
          <motion.div key={selectedKey} {...contentTransition}>
        {sections.map((section, i) => (
          <div key={i} className={styles.sectionBlock}>
            {section.title ? (
              <h2 className={selectedKey === 'appendix' && i >= 1 && i <= 6 ? styles.cardSubTitle : styles.cardTitle}>
                {section.title}
              </h2>
            ) : null}
            {section.bodyIntro != null && (
              <div className={`${styles.body} ${section.body != null && section.bulletBody ? styles.bodyIntroGap : ''}`}>
                {section.bodyIntro}
              </div>
            )}
            {section.body != null &&
              (section.bulletBody ? (
                <ContentBodyWithBullets text={section.body} noIndent={section.bulletBodyNoIndent} noGap={section.bulletBodyNoGap} />
              ) : (
                <div className={styles.body}>{section.body}</div>
              ))}
            {section.table2Col != null && section.table2Col.length > 0 && (
              <div className={styles.tableWrap}>
                <table className={styles.dataTable}>
                  <thead>
                    <tr>
                      <th>분류</th>
                      <th>특징</th>
                    </tr>
                  </thead>
                  <tbody>
                    {section.table2Col.map((row, ri) => (
                      <tr key={ri}>
                        <td className={styles.tableCategory}>{row.분류}</td>
                        <td>{row.특징}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}
            {section.table != null && section.table.length > 0 && (
              <div className={styles.tableWrap}>
                <table className={styles.dataTable}>
                  <thead>
                    <tr>
                      <th>{(section.tableHeaders ?? ['분류', '특징', '참고'])[0]}</th>
                      <th>{(section.tableHeaders ?? ['분류', '특징', '참고'])[1]}</th>
                      <th>{(section.tableHeaders ?? ['분류', '특징', '참고'])[2]}</th>
                    </tr>
                  </thead>
                  <tbody>
                    {section.table.map((row, ri) => (
                      <tr key={ri}>
                        <td className={styles.tableCategory}>{row.분류}</td>
                        <td>{row.특징}</td>
                        <td>{row.참고}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}
            {section.blockquote != null && section.blockquote.length > 0 && (
              <blockquote className={styles.highlightBox}>
                {section.blockquote.split('\n\n').map((p, i) => (
                  <p key={i} className={styles.highlightBoxParagraph}>
                    {p.split(/(__[^_]+__)/g).map((part, j) =>
                      part.startsWith('__') && part.endsWith('__') ? (
                        <u key={j}>{part.slice(2, -2)}</u>
                      ) : (
                        part
                      )
                    )}
                  </p>
                ))}
              </blockquote>
            )}
            {section.linkList != null && section.linkList.length > 0 && (
              <ul className={styles.linkList}>
                {section.linkList.map((item, idx) => (
                  <li key={idx}>
                    <a href={item.url} target="_blank" rel="noopener noreferrer">
                      {item.name}
                    </a>
                  </li>
                ))}
              </ul>
            )}
            {section.tabbedCases != null && section.tabbedCases.length > 0 && (
              <CompanyTabs cases={section.tabbedCases} sectionId={1000 + i} />
            )}
          </div>
        ))}
          </motion.div>
        </AnimatePresence>
      </div>
    )
  }

  if (GLOBAL_KEYS.includes(selectedKey)) {
    return (
      <div className={styles.card}>
        <AnimatePresence mode="wait">
          <motion.div key={selectedKey} {...contentTransition}>
            <h2 className={styles.cardTitle}>글로벌 기준</h2>
            <p className={styles.cardDesc}>
              일관성, 피드백, 단순성, 접근성에 따른 기업별 적용 사례입니다.
            </p>
            <div className={styles.principleList}>
              {principlesData.map((principle) => (
                <PrincipleSection key={principle.id} principle={principle} />
              ))}
            </div>
          </motion.div>
        </AnimatePresence>
      </div>
    )
  }

  const text = contentByKey[selectedKey as keyof typeof contentByKey]
  const cardTitle = selectedKey === 'purpose' ? 'Overview' : '임시 타이틀'

  return (
    <div className={styles.card}>
      <AnimatePresence mode="wait">
        <motion.div key={selectedKey} {...contentTransition}>
          <h2 className={styles.cardTitle}>{cardTitle}</h2>
          <div className={styles.bodyIntro}>{text}</div>
        </motion.div>
      </AnimatePresence>
    </div>
  )
}
