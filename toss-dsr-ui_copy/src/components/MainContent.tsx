import { principlesData } from '../data/principles'
import { contentByKey, contentSectionsByKey } from '../data/content'
import type { ContentKey } from '../types'
import { PrincipleSection } from './PrincipleSection'
import { CompanyTabs } from './CompanyTabs'
import { ContentBodyWithBullets } from './ContentBodyWithBullets'
import styles from './MainContent.module.css'

interface MainContentProps {
  selectedKey: ContentKey | null
}

/** 글로벌 기준 탭: 일관성·피드백·단순성·접근성 등 원칙 목록 표시 */
const GLOBAL_KEYS: ContentKey[] = [
  'snackbar-global',
  'bottomsheet-global',
  'dialog-global',
]

export function MainContent({ selectedKey }: MainContentProps) {
  if (!selectedKey) {
    return (
      <div className={styles.card}>
        <p className={styles.placeholder}>
          왼쪽 메뉴에서 항목을 선택해 주세요.
        </p>
      </div>
    )
  }

  const sections = contentSectionsByKey[selectedKey]
  if (sections?.length) {
    return (
      <div className={styles.card}>
        {sections.map((section, i) => (
          <div key={i} className={styles.sectionBlock}>
            <h2 className={styles.cardTitle}>{section.title}</h2>
            {section.body != null &&
              (section.bulletBody ? (
                <ContentBodyWithBullets text={section.body} />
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
                      <th>분류</th>
                      <th>특징</th>
                      <th>참고</th>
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
            {section.tabbedCases != null && section.tabbedCases.length > 0 && (
              <CompanyTabs cases={section.tabbedCases} sectionId={1000 + i} />
            )}
          </div>
        ))}
      </div>
    )
  }

  if (GLOBAL_KEYS.includes(selectedKey)) {
    return (
      <div className={styles.card}>
        <h2 className={styles.cardTitle}>글로벌 기준</h2>
        <p className={styles.cardDesc}>
          일관성, 피드백, 단순성, 접근성에 따른 기업별 적용 사례입니다.
        </p>
        <div className={styles.principleList}>
          {principlesData.map((principle) => (
            <PrincipleSection key={principle.id} principle={principle} />
          ))}
        </div>
      </div>
    )
  }

  const text = contentByKey[selectedKey as keyof typeof contentByKey]
  const cardTitle = selectedKey === 'purpose' ? '목적' : '임시 타이틀'

  return (
    <div className={styles.card}>
      <h2 className={styles.cardTitle}>{cardTitle}</h2>
      <div className={styles.body}>{text}</div>
    </div>
  )
}
